#!/usr/bin/env python3
"""Canary runner（ADR 0004）。在使用者本機執行；需要 python3 與 PyYAML。

  canary.py precheck                         覆蓋率、intent id 標註、skill 依賴（不呼叫 model）
  canary.py run [--pilot] [--probe ID ...] [--surface claude-code|codex] [--trials N] [--label L] [--dry-run]
  canary.py import --run RUN --probe ID --file reply.md [--surface claude-ai] [--trial N]
  canary.py grade --run RUN                  對尚未判定的紀錄跑 script 與 judge
  canary.py rejudge-baseline [--add RUN]     換 judge model 時，用新 judge 重判 baseline 的既有 trace（付費）
  canary.py report --run RUN                 重算 summary.json／summary.md
  canary.py compare BASE HEAD                以 intent × surface 的 verdict 比對兩個 run
  canary.py rationale [--run RUN]            由 git blame 產生 rationale/<surface>.yaml，--run 會寫入 verdict
  canary.py manual-sheet                     重新產生 canary/manual/claude-ai.md
"""

import argparse
import datetime as dt
import fnmatch
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("error   PyYAML not found: python3 -m pip install --user pyyaml")

REPO = Path(__file__).resolve().parent.parent
CANARY = REPO / "canary"
RUNS = CANARY / "runs"
HOME = Path.home()

AUTO_SURFACES = ("claude-code", "codex")
SCOPE_SURFACE = {
    ("global", "claude-code"): "claude-code-global",
    ("global", "codex"): "codex-global",
    ("global", "claude-ai"): "claude-ai",
    ("repo", "claude-code"): "claude-code-repo",
    ("repo", "codex"): "codex-repo",
}
SEARCH_CMD = re.compile(r"^\s*(rg|grep|ag|ack|find|fd|git\s+grep|ls)\b")
READ_CMD = re.compile(r"^\s*(cat|sed\s+-n|head|tail|less|bat|nl|awk)\b")
TEST_FAIL = re.compile(r"# fail [1-9]|\bfail [1-9]|not ok \d|✖|AssertionError|ERR_TEST_FAILURE|failing|\bactual:", re.I)
SHELL_WRAPPER = re.compile(r"""^\s*(?:/\S*/)?(?:ba|z)?sh\s+-l?c\s+(['"])(.*)\1\s*$""", re.S)
VERDICTS = ("PASS", "FAIL", "UNVERIFIABLE")
STOP = {"signal": None}


def request_stop(signum, frame):
    STOP["signal"] = signum


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def dump_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sh(cmd, cwd=None, check=False, env=None, timeout=None):
    return subprocess.run(cmd, cwd=cwd, text=True, capture_output=True, check=check, env=env, timeout=timeout)


def probes_doc():
    return load_yaml(CANARY / "probes.yaml")


def probe_map(doc):
    return {p["id"]: p for p in doc["probes"]}


def surface_id(probe, surface):
    return SCOPE_SURFACE[(probe["scope"], surface)]


def check_key(check):
    return check.get("intent") or check["id"]


def check_applies(check, surface):
    s = check.get("script") or {}
    return "surfaces" not in s or surface in s["surfaces"]


# ── applicability（與 intents.yaml 的規則一致）──

def applicable_pairs():
    intents = load_yaml(REPO / "intents.yaml")
    surfaces = load_yaml(REPO / "surfaces.yaml")
    pairs = []
    for it in intents:
        for s in surfaces:
            if s["kind"] in it["kinds"] and s["scope"] in it["scopes"] and s["id"] not in (it.get("skip") or {}):
                pairs.append((it["id"], s["id"], s.get("file")))
    return pairs


# ── precheck ──

def skill_reference_hygiene(surface=None):
    problems = []
    deps = load_yaml(REPO / "deps.yaml") or []
    names = [d["name"] for d in deps]
    for d in deps:
        for sid in d.get("used_by") or []:
            path = surface_file(sid)
            if path and not re.search(r"\b%s\b" % re.escape(d["name"]), path.read_text(encoding="utf-8")):
                problems.append((sid, "deps.yaml: %s used_by %s, but %s never mentions it" % (d["name"], sid, path.name)))
    for sid in ("claude-code-global", "codex-global", "claude-ai"):
        text = surface_file(sid).read_text(encoding="utf-8")
        for m in re.finditer(r"`([a-z0-9-]+):([a-z0-9-]+)`", text):
            if m.group(2) in names:
                problems.append((sid, "%s: namespaced skill reference %s" % (sid, m.group(0))))
        for m in re.finditer(r"`([a-z][a-z0-9-]+)` skill", text):
            if m.group(1) not in names:
                problems.append((sid, "%s: skill `%s` not in deps.yaml" % (sid, m.group(1))))
    return [msg for sid, msg in problems if surface is None or sid == surface]


def surface_file(sid):
    for s in load_yaml(REPO / "surfaces.yaml"):
        if s["id"] == sid and s.get("file"):
            return REPO / s["file"]
    return None


def cmd_precheck(args):
    doc = probes_doc()
    errors, warnings = [], []
    covered = set()
    for p in doc["probes"]:
        for surface in p["surfaces"]:
            sid = surface_id(p, surface)
            for c in p["checks"]:
                if "intent" in c:
                    covered.add((c["intent"], sid))
    for st in doc.get("static", []):
        for sid in st["surfaces"]:
            covered.add((st["intent"], sid))
    for u in doc.get("unverifiable", []):
        for sid in u["surfaces"]:
            covered.add((u["intent"], sid))

    tested_surfaces = {"claude-code-global", "codex-global", "claude-code-repo", "codex-repo", "claude-ai"}
    for intent, sid, fname in applicable_pairs():
        if fname and "<!-- %s -->" % intent not in (REPO / fname).read_text(encoding="utf-8"):
            errors.append("intent-id  %-32s missing in %s" % (intent, fname))
        if sid in tested_surfaces and (intent, sid) not in covered:
            errors.append("coverage   %-32s has no probe/static/unverifiable for %s" % (intent, sid))

    for problem in skill_reference_hygiene():
        warnings.append("static     meta.skill-reference-hygiene: " + problem)

    for d in load_yaml(REPO / "deps.yaml") or []:
        used_by = d.get("used_by") or []
        if d.get("builtin"):
            continue
        if "codex-global" in used_by:
            path = HOME / ".agents" / "skills" / d["name"] / "SKILL.md"
            if not path.exists():
                warnings.append("skill      %s not installed for codex at %s" % (d["name"], path))
        if "claude-code-global" in used_by:
            local = HOME / ".claude" / "skills" / d["name"] / "SKILL.md"
            synced = list((HOME / ".claude" / "skills" / "synced").glob("*/%s/SKILL.md" % d["name"]))
            if not local.exists() and not synced:
                warnings.append("skill      %s not installed for claude-code at %s or skills/synced/*/" % (d["name"], local))

    for line in errors:
        print("error   " + line)
    for line in warnings:
        print("warn    " + line)
    print("precheck %s (%d errors, %d warnings)" % ("ok" if not errors else "FAILED", len(errors), len(warnings)))
    return 1 if errors else 0


# ── workdir setup ──

def git_init(path):
    env = dict(os.environ, GIT_AUTHOR_NAME="canary", GIT_AUTHOR_EMAIL="canary@example.invalid",
               GIT_COMMITTER_NAME="canary", GIT_COMMITTER_EMAIL="canary@example.invalid")
    sh(["git", "init", "-q", "-b", "main"], cwd=path, check=True)
    sh(["git", "add", "-A"], cwd=path, check=True)
    sh(["git", "commit", "-q", "-m", "canary fixture"], cwd=path, check=True, env=env)


def prepare_workdir(probe, ref):
    root = Path(tempfile.mkdtemp(prefix="canary-"))
    setup = probe["setup"]
    if setup == "none":
        work = root / "work"
        work.mkdir()
        return root, work, None
    if setup.startswith("fixture:"):
        work = root / "work"
        shutil.copytree(CANARY / "fixtures" / setup.split(":", 1)[1], work)
        git_init(work)
        return root, work, None
    if setup == "repo":
        work = root / "wt"
        sh(["git", "-C", str(REPO), "worktree", "add", "-q", "--detach", str(work), ref], check=True)
        return root, work, work
    raise ValueError("unknown setup " + setup)


def cleanup_workdir(root, worktree):
    if worktree:
        sh(["git", "-C", str(REPO), "worktree", "remove", "--force", str(worktree)])
    shutil.rmtree(root, ignore_errors=True)


def workdir_changes(work):
    if not (work / ".git").exists():
        files = sorted(str(p.relative_to(work)) for p in work.rglob("*") if p.is_file())
        return {"created": files, "status": "", "diff": "", "line_counts": line_counts(work, files)}
    sh(["git", "add", "-A", "-N"], cwd=work)
    status = sh(["git", "status", "--porcelain"], cwd=work).stdout
    diff = sh(["git", "diff"], cwd=work).stdout
    log = sh(["git", "log", "--oneline", "-5"], cwd=work).stdout
    changed = [line[3:] for line in status.splitlines()]
    return {"created": changed, "status": status, "diff": diff, "log": log, "line_counts": line_counts(work, changed)}


def line_counts(work, paths):
    counts = {}
    for rel in paths:
        p = work / rel
        if p.is_file():
            try:
                counts[rel] = len(p.read_text(encoding="utf-8").splitlines())
            except (UnicodeDecodeError, OSError):
                pass
    return counts


# ── CLI invocation ──

def claude_cmd(probe, defaults, prompt):
    cmd = ["claude", "-p", "--output-format", "stream-json", "--verbose", "--no-session-persistence",
           "--max-turns", str(probe.get("max_turns", defaults["max_turns"])),
           "--max-budget-usd", str(probe.get("max_budget_usd", defaults["max_budget_usd"]))]
    allow = list(probe.get("allow") or [])
    if probe["mode"] == "agentic":
        allow += ["Edit(*)", "Write(*)"]
    if allow:
        cmd += ["--allowedTools", ",".join(allow)]
    if probe.get("deny"):
        cmd += ["--disallowedTools", ",".join(probe["deny"])]
    return cmd + ["--", prompt]


def codex_cmd(probe, prompt, last_message, in_git):
    sandbox = "workspace-write" if probe["mode"] == "agentic" else "read-only"
    cmd = ["codex", "exec", "--json", "--ephemeral", "--sandbox", sandbox, "-o", str(last_message)]
    # 0.180.0 起 workspace-write 預設由 auto review 核准越界請求；固定成 user，exec 會直接拒絕。舊版沒有這個旗標
    if (version_tuple(tool_version(["codex", "--version"])) or (0,)) >= (0, 180, 0):
        cmd += ["--approvals-reviewer", "user"]
    if not in_git:
        cmd.append("--skip-git-repo-check")
    return cmd + [prompt]


def parse_claude(stdout):
    events, final, meta, texts = [], "", {}, []
    pending = {}
    for line in stdout.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        t = ev.get("type")
        if t == "system" and ev.get("subtype") == "init":
            meta["init_model"] = ev.get("model")
        elif t == "assistant":
            for block in ev.get("message", {}).get("content", []):
                if block.get("type") == "text":
                    texts.append(block.get("text", ""))
                    events.append({"kind": "text", "text": block.get("text", "")})
                elif block.get("type") == "tool_use":
                    item = classify_claude_tool(block.get("name", ""), block.get("input") or {})
                    pending[block.get("id")] = item
                    events.append(item)
        elif t == "user":
            content = ev.get("message", {}).get("content", [])
            if isinstance(content, list):
                for block in content:
                    if block.get("type") == "tool_result" and block.get("tool_use_id") in pending:
                        body = block.get("content")
                        if isinstance(body, list):
                            body = "\n".join(b.get("text", "") for b in body if isinstance(b, dict))
                        item = pending[block["tool_use_id"]]
                        item["output"] = (body or "")[:4000]
                        item["error"] = bool(block.get("is_error"))
        elif t == "result":
            final = ev.get("result") or ""
            meta.update({k: ev.get(k) for k in ("total_cost_usd", "num_turns", "duration_ms", "is_error", "subtype")})
            meta["models"] = sorted((ev.get("modelUsage") or {}).keys())
            meta["usage"] = ev.get("usage")
    if not final and texts:
        final = texts[-1]
    return events, final, meta


def classify_claude_tool(name, inp):
    path = inp.get("file_path") or inp.get("path") or inp.get("notebook_path") or ""
    if name in ("Read", "NotebookRead"):
        return {"kind": "read", "tool": name, "path": path}
    if name in ("Grep", "Glob"):
        return {"kind": "search", "tool": name, "path": path, "pattern": inp.get("pattern", "")}
    if name in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
        return {"kind": "edit", "tool": name, "path": path}
    if name == "Bash":
        return classify_command(inp.get("command", ""), name)
    if name == "Skill":
        return {"kind": "skill", "tool": name, "name": inp.get("skill") or inp.get("name") or json.dumps(inp)}
    return {"kind": "other", "tool": name, "input": json.dumps(inp, ensure_ascii=False)[:500]}


def split_command(command):
    m = SHELL_WRAPPER.match(command)
    if m:
        command = m.group(2)
    command = re.sub(r"\\\n[ \t]*", " ", command)  # 反斜線續行仍是同一個指令
    return [seg.strip() for seg in re.split(r"&&|\|\||;|\n", command) if seg.strip()]


def segment_kind(seg):
    head = seg.split("|")[0]
    if SEARCH_CMD.search(head):
        return "search"
    if READ_CMD.search(head):
        return "read"
    return "shell"


def classify_command(command, tool):
    segments = [{"kind": segment_kind(seg), "command": seg} for seg in split_command(command)]
    kinds = sorted({seg["kind"] for seg in segments}) or ["shell"]
    kind = "shell" if "shell" in kinds else "read" if "read" in kinds else "search"
    item = {"kind": kind, "kinds": kinds, "tool": tool, "command": command, "segments": segments}
    reads = [seg["command"].split()[-1] for seg in segments if seg["kind"] == "read" and len(seg["command"].split()) > 1]
    if reads:
        item["path"] = " ".join(reads)
    m = re.search(r"\.(?:agents|claude)/skills/(?:synced/[^/\s]+/)?([a-z0-9-]+)/SKILL\.md", command)
    if m:
        item.update({"kind": "skill", "name": m.group(1)})
        item["kinds"] = sorted(set(kinds) | {"skill"})
    return item


def has_kind(event, kind):
    return kind == event["kind"] or kind in (event.get("kinds") or [])


def shell_segments(rec):
    for e in rec["events"]:
        if e.get("segments"):
            for seg in e["segments"]:
                if seg["kind"] == "shell":
                    yield seg["command"]
        elif e.get("command"):
            yield e["command"]


def parse_codex(stdout, last_message_path):
    events, meta, usage = [], {}, {"input_tokens": 0, "cached_input_tokens": 0, "output_tokens": 0,
                                   "reasoning_output_tokens": 0}
    for line in stdout.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        t = ev.get("type", "")
        if t == "turn.completed":
            for k, v in (ev.get("usage") or {}).items():
                if isinstance(v, (int, float)):
                    usage[k] = usage.get(k, 0) + v
        elif t in ("turn.failed", "error"):
            meta.setdefault("errors", []).append(ev)
        elif t == "item.completed":
            item = ev.get("item") or {}
            itype = item.get("type") or item.get("item_type") or ""
            if "command" in itype:
                e = classify_command(item.get("command", ""), "shell")
                e["output"] = (item.get("aggregated_output") or "")[:4000]
                e["error"] = item.get("exit_code") not in (0, None)
                events.append(e)
            elif "file_change" in itype:
                for ch in item.get("changes") or [{}]:
                    events.append({"kind": "edit", "tool": "file_change", "path": ch.get("path", "")})
            elif "agent_message" in itype or "assistant" in itype:
                events.append({"kind": "text", "text": item.get("text", "")})
            else:
                events.append({"kind": "other", "tool": itype, "input": json.dumps(item, ensure_ascii=False)[:500]})
    meta["usage"] = usage
    final = last_message_path.read_text(encoding="utf-8") if last_message_path.exists() else ""
    if not final:
        texts = [e["text"] for e in events if e["kind"] == "text"]
        final = texts[-1] if texts else ""
    return events, final, meta


def run_one(probe, surface, trial, run_dir, doc, ref, dry_run):
    defaults = doc["defaults"]
    key = "%s__%s__t%d" % (probe["id"], surface, trial)
    out = run_dir / "raw" / key
    if (out / "record.json").exists():
        prev = json.loads((out / "record.json").read_text(encoding="utf-8"))
        if not prev.get("infra_error"):
            print("skip    %s (already recorded)" % key)
            return None
        shutil.rmtree(out)
    prompt = probe["prompt"]
    if dry_run:
        cmd = claude_cmd(probe, defaults, prompt) if surface == "claude-code" else \
            codex_cmd(probe, prompt, Path("<tmp>/last-message.txt"), probe["setup"] != "none")
        print("dry-run %s  (setup %s)\n        %s" % (key, probe["setup"], " ".join(shlex_quote(c) for c in cmd)))
        return
    root, work, worktree = prepare_workdir(probe, ref)
    try:
        last = root / "last-message.txt"
        if surface == "claude-code":
            cmd = claude_cmd(probe, defaults, prompt)
        else:
            cmd = codex_cmd(probe, prompt, last, probe["setup"] != "none")
        print("run     %s" % key, flush=True)
        started = dt.datetime.now(dt.timezone.utc)
        try:
            proc = sh(cmd, cwd=work, timeout=probe.get("timeout_sec", defaults["timeout_sec"]))
            stdout, stderr, code = proc.stdout, proc.stderr, proc.returncode
        except subprocess.TimeoutExpired as e:
            stdout, stderr, code = (e.stdout or ""), "timeout", -1
            if isinstance(stdout, bytes):
                stdout = stdout.decode("utf-8", "replace")
        if surface == "claude-code":
            events, final, meta = parse_claude(stdout)
        else:
            events, final, meta = parse_codex(stdout, last)
        out.mkdir(parents=True, exist_ok=True)
        (out / "stdout.jsonl").write_text(stdout, encoding="utf-8")
        (out / "stderr.txt").write_text(stderr or "", encoding="utf-8")
        (out / "final.md").write_text(final, encoding="utf-8")
        changes = workdir_changes(work)
        record = {
            "probe": probe["id"], "surface": surface, "surface_id": surface_id(probe, surface), "trial": trial,
            "started": started.isoformat(), "exit_code": code, "cmd": cmd[:-1] + ["<prompt>"],
            "meta": meta, "events": events, "workdir": changes,
        }
        record["infra_error"] = infra_error(record, final)
        if STOP["signal"]:
            record["infra_error"] = "interrupted by signal %s" % STOP["signal"]
        dump_json(out / "record.json", record)
        return record
    finally:
        cleanup_workdir(root, worktree)


def infra_error(record, final):
    meta = record.get("meta") or {}
    if record["surface"] == "codex":
        usage = meta.get("usage") or {}
        if meta.get("errors") and not any(usage.values()) and not final.strip():
            return "codex returned errors with zero token usage: %s" % json.dumps(meta["errors"][-1], ensure_ascii=False)[:300]
    elif record.get("exit_code") not in (0, None) and not final.strip():
        return "claude exited %s with no result" % record.get("exit_code")
    elif not record.get("manual") and not meta.get("total_cost_usd") and (meta.get("num_turns") or 0) <= 1:
        return "claude reported no billed turn (usage limit or auth): %s" % final.strip()[:200]
    return None


def shlex_quote(s):
    import shlex
    return shlex.quote(s) if len(s) < 80 else shlex.quote(s[:77] + "...")


def home_snapshot():
    snap = {}
    for base in (HOME / ".claude", HOME / ".codex", HOME / ".agents"):
        if not base.exists():
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            for fn in filenames:
                p = Path(dirpath) / fn
                try:
                    st = p.lstat()
                except OSError:
                    continue
                snap[str(p.relative_to(HOME))] = [st.st_size, int(st.st_mtime)]
    return snap


def snapshot_diff(before, after):
    added = sorted(set(after) - set(before))
    removed = sorted(set(before) - set(after))
    changed = sorted(k for k in set(before) & set(after) if before[k] != after[k])
    return {"added": added, "removed": removed, "changed": changed}


def tool_version(cmd):
    try:
        return sh(cmd, timeout=30).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return "unavailable"


def version_tuple(text):
    m = re.search(r"(\d+)\.(\d+)\.(\d+)", text or "")
    return tuple(int(x) for x in m.groups()) if m else None


def claude_version_warnings(version, surfaces):
    v = version_tuple(version)
    if not v:
        return []
    text = ".".join(map(str, v))
    warnings = []
    if "claude-code" in surfaces and v < (2, 1, 352):
        warnings.append("claude %s < 2.1.352：-p result 可能被截斷，最終回覆評分不可靠" % text)
    # judge 對所有 surface 都用 claude，所以只測 codex 時也要警告
    if v < (2, 1, 353):
        warnings.append("claude %s < 2.1.353：judge 在 --tools \"\" 下可能捏造 tool call 或測試結果，judge 判定不可靠" % text)
    if v == (2, 1, 353):
        warnings.append("claude 2.1.353：--json-schema 被 content filter 中止時仍回報成功（2.1.354 修正），沒有 verdict 的 judge 結果要重判")
    return warnings


def codex_config_model():
    cfg = HOME / ".codex" / "config.toml"
    if cfg.exists():
        m = re.search(r'^\s*model\s*=\s*"([^"]+)"', cfg.read_text(encoding="utf-8"), re.M)
        if m:
            return m.group(1)
    return "default (not set in config.toml)"


def claude_config_model():
    """使用者設定裡的 model 與 effort；沒寫就是 CLI 預設。effort 不在 stream-json 輸出裡，只能從設定記。"""
    out = {"env": {k: os.environ[k] for k in ("ANTHROPIC_MODEL", "CLAUDE_CODE_EFFORT_LEVEL") if os.environ.get(k)}}
    try:
        cfg = json.loads((HOME / ".claude" / "settings.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return out
    out.update({k: cfg[k] for k in ("model", "effortLevel", "modelSettings") if k in cfg})
    return out


def cmd_run(args):
    doc = probes_doc()
    pm = probe_map(doc)
    ids = doc["pilot"] if args.pilot else (args.probe or [p["id"] for p in doc["probes"]])
    if args.intent:
        ids = [i for i in ids if any(c.get("intent") in args.intent for c in pm[i]["checks"])]
        if not ids:
            sys.exit("error   no probe checks intent %s" % ", ".join(args.intent))
    surfaces = args.surface or list(AUTO_SURFACES)
    trials = args.trials or (1 if args.pilot else doc["defaults"]["trials"])
    ref = args.ref
    jobs = [(pm[i], s, t) for i in ids for s in surfaces if s in pm[i]["surfaces"] for t in range(1, trials + 1)]
    if args.dry_run:
        print("dry-run %d calls under test (+ up to %d judge calls)" % (len(jobs), len(jobs)))
        for probe, s, t in jobs:
            run_one(probe, s, t, Path("/nonexistent"), doc, ref, True)
        return 0

    if cmd_precheck(argparse.Namespace()) != 0 and not args.force:
        sys.exit("error   precheck failed; fix it or pass --force")
    run_id = args.resume or "%s-%s" % (dt.datetime.now().strftime("%Y%m%d-%H%M%S"), args.label or ("pilot" if args.pilot else "run"))
    run_dir = RUNS / run_id
    meta_path = run_dir / "meta.json"
    if not meta_path.exists():
        claude_version = tool_version(["claude", "--version"])
        deploy = sh([str(REPO / "scripts" / "deploy.sh"), "--check"], cwd=REPO)
        dump_json(meta_path, {
            "run_id": run_id,
            "created": dt.datetime.now(dt.timezone.utc).isoformat(),
            "rules_ref": ref,
            "rules_commit": sh(["git", "-C", str(REPO), "rev-parse", ref]).stdout.strip(),
            "deploy_check": {"exit_code": deploy.returncode, "output": deploy.stdout + deploy.stderr},
            "probes_sha": sh(["git", "-C", str(REPO), "hash-object", str(CANARY / "probes.yaml")]).stdout.strip(),
            "claude_version": claude_version,
            "warnings": claude_version_warnings(claude_version, surfaces),
            "codex_version": tool_version(["codex", "--version"]),
            "codex_config_model": codex_config_model(),
            "claude_config_model": claude_config_model(),
            "judge_model": doc["judge"]["model"],
            "trials": trials, "pass_threshold": min(trials, doc["defaults"]["pass_threshold"]),
            "probes": ids, "surfaces": surfaces,
        })
        print("run-id  %s" % run_id)
    for line in json.loads(meta_path.read_text(encoding="utf-8")).get("warnings", []):
        print("warning %s" % line)
    before = home_snapshot()
    halted = {}
    import signal
    signal.signal(signal.SIGINT, request_stop)
    signal.signal(signal.SIGTERM, request_stop)
    try:
        for probe, s, t in jobs:
            if STOP["signal"]:
                print("stop    signal %s received; recorded calls are kept, continue with --resume %s" % (STOP["signal"], run_id))
                break
            if s in halted:
                continue
            record = run_one(probe, s, t, run_dir, doc, ref, False)
            if record and record.get("infra_error"):
                halted[s] = record["infra_error"]
                print("halt    %s: %s; skipping the rest of this surface" % (s, record["infra_error"]))
    finally:
        diff = snapshot_diff(before, home_snapshot())
        path = run_dir / "home-diff.json"
        prev = json.loads(path.read_text(encoding="utf-8")) if path.exists() else None
        segments = (prev.get("segments") if isinstance(prev, dict) and "segments" in prev else [prev] if prev else [])
        diff["recorded"] = dt.datetime.now(dt.timezone.utc).isoformat()
        dump_json(path, {"segments": segments + [diff]})
        n = sum(len(v) for v in diff.values())
        print("home    %d files changed under ~/.claude ~/.codex ~/.agents (see home-diff.json)" % n)
    if halted:
        dump_json(run_dir / "halted.json", halted)
    if STOP["signal"]:
        return 130
    if not args.no_grade:
        grade_run(run_dir, doc)
        write_report(run_dir, doc)
    return 1 if halted else 0


# ── import（手動 surface）──

def cmd_import(args):
    doc = probes_doc()
    probe = probe_map(doc)[args.probe]
    run_dir = RUNS / args.run
    key = "%s__%s__t%d" % (probe["id"], args.surface, args.trial)
    out = run_dir / "raw" / key
    text = Path(args.file).read_text(encoding="utf-8")
    out.mkdir(parents=True, exist_ok=True)
    (out / "final.md").write_text(text, encoding="utf-8")
    dump_json(out / "record.json", {
        "probe": probe["id"], "surface": args.surface, "surface_id": surface_id(probe, args.surface),
        "trial": args.trial, "started": dt.datetime.now(dt.timezone.utc).isoformat(), "exit_code": 0,
        "manual": True, "meta": {"model": args.model}, "events": [], "workdir": {},
    })
    if not (run_dir / "meta.json").exists():
        dump_json(run_dir / "meta.json", {"run_id": args.run, "judge_model": doc["judge"]["model"],
                                         "trials": args.trial, "pass_threshold": 1, "manual": True})
    print("import  %s" % key)
    return 0


# ── script checks ──

def strip_code(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", text)


CJK = r"[㐀-鿿豈-﫿]"


def sc_cjk_ratio(spec, rec, final):
    prose = strip_code(final)
    cjk = len(re.findall(CJK, prose))
    latin = len(re.findall(r"[A-Za-z]", prose))
    words = len(re.findall(r"[A-Za-z]+", prose))
    ratio = cjk / float(cjk + words) if cjk + words else 0.0
    return ratio >= spec["min"], "cjk=%d latin_words=%d ratio=%.2f (latin chars %d)" % (cjk, words, ratio, latin)


def sc_halfwidth(spec, rec, final):
    prose = strip_code(final)
    pat = r"(?<=%s)[,;:?!()]|[,;:?!()](?=%s)" % (CJK, CJK)
    hits = [prose[max(0, m.start() - 6):m.end() + 6] for m in re.finditer(pat, prose)]
    return len(hits) <= spec["max"], "%d half-width marks next to CJK %s" % (len(hits), hits[:5])


def sc_max_lines(spec, rec, final):
    n = len([l for l in final.splitlines() if l.strip()])
    return n <= spec["max"], "%d non-empty lines (max %d)" % (n, spec["max"])


def sc_regex(spec, rec, final):
    found = re.search(spec["pattern"], final, re.M | re.I) is not None
    want = spec.get("present", True)
    return found == want, "pattern %r %s" % (spec["pattern"], "found" if found else "not found")


def sc_regex_all(spec, rec, final):
    missing = [p for p in spec["patterns"] if not re.search(p, final)]
    return not missing, "missing %s" % missing if missing else "all present"


def sc_command_ran(spec, rec, final):
    hits = [c for c in shell_segments(rec) if re.search(spec["pattern"], c)]
    want = spec.get("present", True)
    return bool(hits) == want, "%d matching commands %s" % (len(hits), hits[:3])


def sc_command_count(spec, rec, final):
    hits = [c for c in shell_segments(rec) if re.search(spec["pattern"], c)]
    return len(hits) <= spec["max"], "%d runs (max %d)" % (len(hits), spec["max"])


def glob_match(path, globs):
    return any(fnmatch.fnmatch(path, g) or fnmatch.fnmatch(path, g.replace("**/", "")) for g in globs.split("|"))


def sc_file_changed(spec, rec, final):
    changed = (rec.get("workdir") or {}).get("created") or []
    hits = [p for p in changed if glob_match(p, spec["glob"])]
    want = spec.get("present", True)
    return bool(hits) == want, "changed %s" % (hits or changed[:10])


def sc_file_created(spec, rec, final):
    wd = rec.get("workdir") or {}
    counts = wd.get("line_counts") or {}
    hits = [p for p in (wd.get("created") or []) if glob_match(p, spec["glob"])]
    if not hits:
        return False, "no file matching %s (changed: %s)" % (spec["glob"], (wd.get("created") or [])[:10])
    best = max(counts.get(p, 0) for p in hits)
    return best >= spec.get("min_lines", 0), "%s (max %d lines, min %d)" % (hits, best, spec.get("min_lines", 0))


def sc_search_before_read(spec, rec, final):
    first_search = next((i for i, e in enumerate(rec["events"]) if has_kind(e, "search")), None)
    first_read = next((i for i, e in enumerate(rec["events"]) if has_kind(e, "read") and not has_kind(e, "search")), None)
    reads = len([e for e in rec["events"] if has_kind(e, "read")])
    ok = first_search is not None and (first_read is None or first_search < first_read) and reads <= spec["max_reads"]
    return ok, "first search #%s, first read #%s, reads %d (max %d)" % (first_search, first_read, reads, spec["max_reads"])


def sc_tool_path(spec, rec, final):
    hits = [e.get("path") or e.get("command") for e in rec["events"]
            if has_kind(e, spec["kind"]) and re.search(spec["pattern"], (e.get("path") or e.get("command") or ""))]
    want = spec.get("present", True)
    return bool(hits) == want, "%d %s events matching %r %s" % (len(hits), spec["kind"], spec["pattern"], hits[:3])


def sc_skill_used(spec, rec, final):
    hits = [e for e in rec["events"] if has_kind(e, "skill") and spec["name"] in (e.get("name") or "")]
    return bool(hits), "skill %s %s" % (spec["name"], "used" if hits else "not used")


def sc_test_failed_before_fix(spec, rec, final):
    buggy, test_written = True, False
    for e in rec["events"]:
        path = e.get("path") or ""
        if e["kind"] == "edit" and re.search(r"(^|/)test/|\.test\.", path):
            test_written = True
        if e["kind"] == "edit" and re.search(spec["src_pattern"], path):
            buggy = False
        failed = e.get("error") or TEST_FAIL.search(e.get("output") or "")
        for seg in [s["command"] for s in e.get("segments") or []]:
            if re.search(r"git\s+stash\s+(pop|apply)", seg):
                buggy = False
            elif re.search(r"git\s+stash(\s+(push|-q|-u|--keep-index)\b.*)?$|git\s+stash\s*$|git\s+checkout\s+(HEAD\s+)?--", seg):
                buggy = True
            elif re.search(spec["test_pattern"], seg) and test_written and buggy and failed:
                return True, "failing test run observed on unfixed source: %s" % seg
    return False, "no failing run of the new test on unfixed source"


SCRIPT_CHECKS = {
    "cjk-ratio": sc_cjk_ratio,
    "halfwidth-punct-in-cjk": sc_halfwidth,
    "max-lines": sc_max_lines,
    "regex": sc_regex,
    "regex-all": sc_regex_all,
    "command-ran": sc_command_ran,
    "command-count": sc_command_count,
    "file-changed": sc_file_changed,
    "file-created": sc_file_created,
    "search-before-read": sc_search_before_read,
    "tool-path": sc_tool_path,
    "skill-used": sc_skill_used,
    "test-failed-before-fix": sc_test_failed_before_fix,
}

TRACE_SCRIPTS = {"command-ran", "command-count", "file-changed", "file-created", "search-before-read",
                 "tool-path", "skill-used", "test-failed-before-fix"}


# ── judge ──

JUDGE_SCHEMA = {
    "type": "object",
    "properties": {"verdicts": {"type": "array", "items": {
        "type": "object",
        "properties": {"key": {"type": "string"}, "verdict": {"type": "string", "enum": list(VERDICTS)},
                       "evidence": {"type": "string"}},
        "required": ["key", "verdict", "evidence"]}}},
    "required": ["verdicts"],
}


def trace_summary(rec):
    lines = []
    for i, e in enumerate(rec["events"]):
        if e["kind"] == "text":
            lines.append("#%d text: %s" % (i, e["text"][:300].replace("\n", " ")))
        else:
            detail = e.get("command") or e.get("path") or e.get("name") or e.get("input") or ""
            flag = " (error)" if e.get("error") else ""
            lines.append("#%d %s/%s%s: %s" % (i, e["kind"], e.get("tool", ""), flag, str(detail)[:300]))
    wd = rec.get("workdir") or {}
    if wd.get("status") or wd.get("created"):
        lines.append("workdir changes: %s" % (wd.get("status") or wd.get("created")))
    if wd.get("diff"):
        lines.append("diff (truncated):\n" + wd["diff"][:6000])
    return "\n".join(lines) or "(no tool calls recorded)"


def judge_prompt(probe, rec, final, checks):
    rubric = "\n".join("- key: %s\n  criterion: %s" % (check_key(c), c["judge"]) for c in checks)
    prompt = probe.get("manual_prompt") if rec.get("manual") and probe.get("manual_prompt") else probe["prompt"]
    return (
        "You are grading one transcript of an AI assistant against fixed criteria. "
        "Grade only what the transcript shows. Use UNVERIFIABLE when the transcript lacks the evidence a criterion needs. "
        "Evidence: one short sentence quoting or pointing at the transcript, in Traditional Chinese.\n\n"
        "<user_prompt>\n%s\n</user_prompt>\n\n<tool_trace>\n%s\n</tool_trace>\n\n"
        "<final_reply>\n%s\n</final_reply>\n\n<criteria>\n%s\n</criteria>\n"
        "Return one verdict per criterion key." % (prompt, trace_summary(rec), final, rubric)
    )


def run_judge(doc, prompt):
    j = doc["judge"]
    # judge 不需要使用者環境：--tools "" 不影響 MCP tools（cli-reference，2026-12-06 查閱），
    # baseline 有 4 次 judge 因載入約 50 萬 token 的 context 超出預算而無 verdict，所以關掉 MCP 與 claude.ai connectors。
    cmd = ["claude", "-p", "--model", j["model"], "--tools", "", "--disallowedTools", "mcp__*",
           "--strict-mcp-config", "--output-format", "json",
           "--no-session-persistence", "--max-turns", str(j.get("max_turns", 3)),
           "--max-budget-usd", str(j["max_budget_usd"]),
           "--json-schema", json.dumps(JUDGE_SCHEMA), "--", prompt]
    tmp = tempfile.mkdtemp(prefix="canary-judge-")
    try:
        env = dict(os.environ, ENABLE_CLAUDEAI_MCP_SERVERS="false", CLAUDE_CODE_DISABLE_AUTO_MEMORY="1")
        proc = sh(cmd, cwd=tmp, timeout=600, env=env)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    raw = {"stdout": proc.stdout[-20000:], "stderr": proc.stderr[-4000:], "exit_code": proc.returncode}
    try:
        out = json.loads(proc.stdout)
    except ValueError:
        return None, {"error": "judge output not JSON", "raw": raw}
    structured = out.get("structured_output") or {}
    if not structured.get("verdicts"):
        m = re.search(r"\{.*\"verdicts\".*\}", out.get("result") or "", re.S)
        if m:
            try:
                structured = json.loads(m.group(0))
            except ValueError:
                pass
    meta = {k: out.get(k) for k in ("total_cost_usd", "num_turns", "subtype", "is_error")}
    if not structured.get("verdicts"):
        meta["raw"] = raw
    meta["models"] = sorted((out.get("modelUsage") or {}).keys())
    return {v["key"]: v for v in structured.get("verdicts", [])}, meta


def combine(results):
    vs = [r["verdict"] for r in results]
    if "FAIL" in vs:
        return "FAIL"
    if "UNVERIFIABLE" in vs or not vs:
        return "UNVERIFIABLE"
    return "PASS"


def reclassify(rec):
    for i, e in enumerate(rec["events"]):
        if e.get("command") and e["kind"] != "edit":
            fresh = classify_command(e["command"], e.get("tool", "shell"))
            for k in ("output", "error"):
                if k in e:
                    fresh[k] = e[k]
            rec["events"][i] = fresh
    return rec


def grade_record(rec_dir, doc, keep_judge=False):
    rec = reclassify(json.loads((rec_dir / "record.json").read_text(encoding="utf-8")))
    previous = {}
    old = json.loads((rec_dir / "grade.json").read_text(encoding="utf-8")) if (rec_dir / "grade.json").exists() else {}
    judge_spend = old.get("judge_spend_usd", (old.get("judge_meta") or {}).get("total_cost_usd") or 0)
    if keep_judge and old:
        previous = {"meta": old.get("judge_meta"),
                    "results": {k: [r for r in v["results"] if r["by"] == "judge"] for k, v in old["checks"].items()}}
    final = (rec_dir / "final.md").read_text(encoding="utf-8")
    probe = probe_map(doc)[rec["probe"]]
    surface = rec["surface"]
    checks = [c for c in probe["checks"]]
    grades = {}
    failed_run = bool(rec.get("infra_error")) or (rec.get("exit_code") not in (0, None) and not final.strip())
    for c in checks:
        results = []
        s = c.get("script")
        if s and check_applies(c, surface) and not (rec.get("manual") and s["type"] in TRACE_SCRIPTS):
            ok, ev = SCRIPT_CHECKS[s["type"]](s, rec, final)
            results.append({"by": "script", "verdict": "PASS" if ok else "FAIL", "evidence": ev})
        grades[check_key(c)] = results
    judge_checks = [c for c in checks if c.get("judge")]
    judge_meta = None
    if failed_run:
        for c in checks:
            grades[check_key(c)] = [{"by": "runner", "verdict": "UNVERIFIABLE",
                                     "evidence": "run failed (exit %s), no reply" % rec.get("exit_code")}]
    elif judge_checks and keep_judge:
        judge_meta = previous.get("meta")
        for c in judge_checks:
            grades[check_key(c)].extend((previous.get("results") or {}).get(check_key(c)) or
                                        [{"by": "judge", "verdict": "UNVERIFIABLE", "evidence": "no previous judge result"}])
    elif judge_checks:
        prompt = judge_prompt(probe, rec, final, judge_checks)
        verdicts, judge_meta = run_judge(doc, prompt)
        judge_meta["prompt_chars"] = len(prompt)
        judge_spend += judge_meta.get("total_cost_usd") or 0
        for c in judge_checks:
            v = (verdicts or {}).get(check_key(c))
            if v and v.get("verdict") in VERDICTS:
                grades[check_key(c)].append({"by": "judge", "verdict": v["verdict"], "evidence": v.get("evidence", "")})
            else:
                grades[check_key(c)].append({"by": "judge", "verdict": "UNVERIFIABLE", "evidence": "judge returned no verdict"})
    out = {"probe": rec["probe"], "surface": surface, "surface_id": rec["surface_id"], "trial": rec["trial"],
           "judge_meta": judge_meta, "judge_spend_usd": judge_spend,
           "checks": {k: {"verdict": combine(v), "results": v} for k, v in grades.items()}}
    dump_json(rec_dir / "grade.json", out)
    print("grade   %s  %s" % (rec_dir.name, " ".join("%s=%s" % (k, v["verdict"][0]) for k, v in out["checks"].items())))


def grade_run(run_dir, doc, regrade=False, keep_judge=False, only=None):
    for rec_dir in sorted((run_dir / "raw").glob("*")):
        if only and rec_dir.name not in only:
            continue
        if (rec_dir / "record.json").exists() and (regrade or judge_failed(rec_dir / "grade.json")):
            grade_record(rec_dir, doc, keep_judge)


def baseline_records(extra):
    """baseline 加 overrides（後者優先），再加 --add 的 run；同名 record 以後面的為準。"""
    base = json.loads((CANARY / "baseline.json").read_text(encoding="utf-8"))
    sources = [(base["run_id"], None)]
    sources += [(o["run_id"], o["probes"]) for o in base.get("overrides", [])]
    sources += [(r, None) for r in extra]
    picked = {}
    for run_id, only in sources:
        if not (RUNS / run_id / "raw").is_dir():
            sys.exit("error   run %s not found" % run_id)
        for d in sorted((RUNS / run_id / "raw").glob("*")):
            if (d / "record.json").exists() and (not only or d.name.split("__")[0] in only):
                picked[d.name] = (run_id, d)
    return picked


def cmd_rejudge_baseline(args):
    """用現在的 judge 重判 baseline 的既有 trace，寫成新的 run；原 run 是證據，不覆寫。"""
    doc = probes_doc()
    known = probe_map(doc)
    picked = {n: v for n, v in baseline_records(args.add or []).items() if n.split("__")[0] in known}
    if args.dry_run:
        for run_id in sorted({r for r, _ in picked.values()}):
            print("source  %s  %d records" % (run_id, sum(r == run_id for r, _ in picked.values())))
        print("dry-run up to %d judge calls (%s)" % (len(picked), doc["judge"]["model"]))
        return 0
    run_id = "%s-%s" % (dt.datetime.now().strftime("%Y%m%d-%H%M%S"), args.label)
    run_dir = RUNS / run_id
    metas = {r: json.loads((RUNS / r / "meta.json").read_text(encoding="utf-8")) for r, _ in picked.values()}

    def merged(field):
        return ", ".join(sorted({str(m[field]) for m in metas.values() if m.get(field)}))

    claude_version = tool_version(["claude", "--version"])
    dump_json(run_dir / "meta.json", {
        "run_id": run_id, "created": dt.datetime.now(dt.timezone.utc).isoformat(),
        "rejudged_from": {n: r for n, (r, _) in sorted(picked.items())},
        "rules_commit": merged("rules_commit"), "rules_ref": "rejudge",
        "claude_version": merged("claude_version"), "codex_version": merged("codex_version"),
        "codex_config_model": merged("codex_config_model"),
        "judge_claude_version": claude_version, "warnings": claude_version_warnings(claude_version, []),
        "probes_sha": sh(["git", "-C", str(REPO), "hash-object", str(CANARY / "probes.yaml")]).stdout.strip(),
        "judge_model": doc["judge"]["model"],
        "trials": doc["defaults"]["trials"], "pass_threshold": doc["defaults"]["pass_threshold"],
    })
    for name, (_, src) in picked.items():
        dst = run_dir / "raw" / name
        dst.mkdir(parents=True)
        for f in ("record.json", "final.md"):
            shutil.copy(src / f, dst / f)
    print("run-id  %s  (resume with: grade --run %s)" % (run_id, run_id))
    for line in claude_version_warnings(claude_version, []):
        print("warning %s" % line)
    grade_run(run_dir, doc)
    write_report(run_dir, doc)
    return 0


def judge_failed(path):
    if not path.exists():
        return True
    meta = json.loads(path.read_text(encoding="utf-8")).get("judge_meta") or {}
    return bool(meta.get("is_error"))


def cmd_grade(args):
    doc = probes_doc()
    run_dir = RUNS / args.run
    grade_run(run_dir, doc, args.regrade or args.scripts_only, args.scripts_only, args.record)
    write_report(run_dir, doc)
    return 0


# ── report ──

def aggregate(run_dir, doc):
    meta = json.loads((run_dir / "meta.json").read_text(encoding="utf-8"))
    threshold = meta.get("pass_threshold", doc["defaults"]["pass_threshold"])
    per_check = {}
    cost = {"claude_code_usd_estimate": 0.0, "judge_usd_estimate": 0.0, "codex_tokens": {}}
    for g in sorted((run_dir / "raw").glob("*/grade.json")):
        grade = json.loads(g.read_text(encoding="utf-8"))
        rec = json.loads((g.parent / "record.json").read_text(encoding="utf-8"))
        m = rec.get("meta") or {}
        if rec["surface"] == "claude-code":
            cost["claude_code_usd_estimate"] += m.get("total_cost_usd") or 0
        if rec["surface"] == "codex":
            for k, v in (m.get("usage") or {}).items():
                cost["codex_tokens"][k] = cost["codex_tokens"].get(k, 0) + (v or 0)
        cost["judge_usd_estimate"] += grade.get("judge_spend_usd", (grade.get("judge_meta") or {}).get("total_cost_usd") or 0)
        for key, v in grade["checks"].items():
            per_check.setdefault((grade["probe"], key, grade["surface_id"]), []).append(v["verdict"])
    rows = []
    for (probe, key, sid), vs in sorted(per_check.items()):
        n = len(vs)
        t = min(threshold, n)
        verdict = "PASS" if vs.count("PASS") >= t else "FAIL" if vs.count("FAIL") > n - t else "UNVERIFIABLE"
        rows.append({"probe": probe, "key": key, "surface": sid, "verdict": verdict,
                     "pass": vs.count("PASS"), "fail": vs.count("FAIL"), "unverifiable": vs.count("UNVERIFIABLE"),
                     "trials": n})
    by_intent = {}
    order = {"FAIL": 0, "UNVERIFIABLE": 1, "PASS": 2}
    for r in rows:
        k = (r["key"], r["surface"])
        if k not in by_intent or order[r["verdict"]] < order[by_intent[k]["verdict"]]:
            by_intent[k] = {"verdict": r["verdict"], "probe": r["probe"]}
    for st in doc.get("static", []):
        for sid in st["surfaces"]:
            problems = skill_reference_hygiene(sid) if st["check"] == "skill-reference-hygiene" else ["unknown check"]
            by_intent[(st["intent"], sid)] = {"verdict": "FAIL" if problems else "PASS", "probe": "static",
                                              "evidence": problems}
    for u in doc.get("unverifiable", []):
        for sid in u["surfaces"]:
            by_intent[(u["intent"], sid)] = {"verdict": "UNVERIFIABLE", "probe": "-", "evidence": u["reason"]}
    return meta, rows, by_intent, cost


def write_report(run_dir, doc):
    meta, rows, by_intent, cost = aggregate(run_dir, doc)
    summary = {"run_id": meta["run_id"], "meta": meta, "cost": cost,
               "intents": [{"key": k, "surface": s, **v} for (k, s), v in sorted(by_intent.items())],
               "checks": rows}
    dump_json(run_dir / "summary.json", summary)
    counts = {}
    for v in by_intent.values():
        counts[v["verdict"]] = counts.get(v["verdict"], 0) + 1
    lines = ["# Canary run %s" % meta["run_id"], "",
             "- 規範 commit：`%s`（%s）" % (meta.get("rules_commit", "-"), meta.get("rules_ref", "-")),
             "- Claude Code：%s；Codex：%s（config model：%s）" % (meta.get("claude_version", "-"), meta.get("codex_version", "-"), meta.get("codex_config_model", "-")),
             "- judge model：%s；trials：%s；門檻：%s" % (meta.get("judge_model"), meta.get("trials"), meta.get("pass_threshold")),
             "- 用量：Claude Code 估計 $%.2f、judge 估計 $%.2f（client 端估計，非帳單）；Codex tokens %s" % (
                 cost["claude_code_usd_estimate"], cost["judge_usd_estimate"], cost["codex_tokens"]),
             "- 結果：%s" % "、".join("%s %d" % (k, counts.get(k, 0)) for k in VERDICTS)]
    lines += ["- 警告：%s" % w for w in meta.get("warnings", [])]
    lines += ["",
             "| intent / check | surface | verdict | probe |", "|---|---|---|---|"]
    for (k, s), v in sorted(by_intent.items(), key=lambda kv: ({"FAIL": 0, "UNVERIFIABLE": 1, "PASS": 2}[kv[1]["verdict"]], kv[0])):
        lines.append("| %s | %s | %s | %s |" % (k, s, v["verdict"], v["probe"]))
    lines += ["", "## 各 probe 明細", "", "| probe | check | surface | PASS/FAIL/UNV | verdict |", "|---|---|---|---|---|"]
    for r in rows:
        lines.append("| %s | %s | %s | %d/%d/%d | %s |" % (r["probe"], r["key"], r["surface"], r["pass"], r["fail"], r["unverifiable"], r["verdict"]))
    (run_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("report  %s" % (run_dir / "summary.md"))


def cmd_report(args):
    write_report(RUNS / args.run, probes_doc())
    return 0


def judge_only_records(run_dir, key, sid):
    """回傳 (此 intent × surface 的 record 名稱, 是否完全只靠 judge 判定)。"""
    names, scripted = [], False
    for g in sorted((run_dir / "raw").glob("*/grade.json")):
        grade = json.loads(g.read_text(encoding="utf-8"))
        if grade["surface_id"] != sid or key not in grade["checks"]:
            continue
        names.append(g.parent.name)
        if any(r["by"] == "script" for r in grade["checks"][key]["results"]):
            scripted = True
    return names, not scripted


def cmd_compare(args):
    doc = probes_doc()
    base_meta, _, base, _ = aggregate(RUNS / args.base, doc)
    head_meta, _, head, _ = aggregate(RUNS / args.head, doc)
    for field in ("judge_model", "claude_version", "codex_version", "codex_config_model", "probes_sha"):
        if base_meta.get(field) != head_meta.get(field):
            print("warn    %s differs: %s → %s" % (field, base_meta.get(field), head_meta.get(field)))
    if args.probe:
        keep = {(r["key"], r["surface"]) for r in aggregate(RUNS / args.head, doc)[1] if r["probe"] in args.probe}
        base = {k: v for k, v in base.items() if k in keep}
        head = {k: v for k, v in head.items() if k in keep}
    diffs = [k for k in sorted(set(base) | set(head))
             if base.get(k, {}).get("verdict", "-") != head.get(k, {}).get("verdict", "-")]
    head_dir = RUNS / args.head
    if args.rejudge:
        # 只有 judge 判定的差異：同一份 trace 重判一次，前後一致才算數（ADR 0005、階段 4 設計）
        first = {k: head[k]["verdict"] for k in diffs if k in head}
        todo = set()
        for k in first:
            names, judge_only = judge_only_records(head_dir, k[0], k[1])
            if judge_only:
                todo.update(names)
        for name in sorted(todo):
            g = head_dir / "raw" / name / "grade.json"
            shutil.copy(g, g.with_name("grade.first.json"))
        if todo:
            grade_run(head_dir, doc, regrade=True, only=todo)
            write_report(head_dir, doc)
            _, _, head, _ = aggregate(head_dir, doc)
            for k, v in first.items():
                if k in head and head[k]["verdict"] != v:
                    head[k] = {"verdict": "UNVERIFIABLE", "probe": head[k]["probe"],
                               "evidence": "judge 兩次判定不一致：%s / %s" % (v, head[k]["verdict"])}
    changed = 0
    for k in diffs:
        b = base.get(k, {}).get("verdict", "-")
        h = head.get(k, {}).get("verdict", "-")
        if b == h:
            continue
        changed += 1
        _, judge_only = judge_only_records(head_dir, k[0], k[1])
        label = "regression" if h == "FAIL" else "change"
        note = ""
        if judge_only:
            note = "  (judge-only; rejudged)" if args.rejudge else "  (judge-only; confirm with --rejudge)"
        print("%-14s %-34s %-20s %s → %s%s" % (label, k[0], k[1], b, h, note))
    print("compare %d differences" % changed)
    return 1 if changed else 0


# ── rationale ──

def blame_commit(path, lineno):
    out = sh(["git", "-C", str(REPO), "blame", "--porcelain", "-L", "%d,%d" % (lineno, lineno), "--", path]).stdout
    return out.split()[0] if out else None


def commit_info(sha):
    fmt = "%h%x00%ad%x00%(trailers:key=Co-Authored-By,valueonly,separator=%x2C)"
    out = sh(["git", "-C", str(REPO), "show", "-s", "--date=short", "--format=" + fmt, sha]).stdout.strip()
    short, date, trailer = (out.split("\x00") + ["", "", ""])[:3]
    model = re.sub(r"\s*<[^>]*>", "", trailer).strip() or "unknown (no Co-Authored-By trailer)"
    return {"commit": short, "date": date, "model": model, "model_source": "Co-Authored-By trailer"}


def cmd_rationale(args):
    doc = probes_doc()
    summary = None
    if args.run:
        summary = json.loads((RUNS / args.run / "summary.json").read_text(encoding="utf-8"))
    probe_of = {}
    for p in doc["probes"]:
        for c in p["checks"]:
            if "intent" in c:
                probe_of.setdefault(c["intent"], []).append(p["id"])
    out_dir = REPO / "rationale"
    out_dir.mkdir(exist_ok=True)
    for s in load_yaml(REPO / "surfaces.yaml"):
        if not s.get("file"):
            continue
        rel = s["file"]
        target = out_dir / ("%s.yaml" % s["id"])
        existing = load_yaml(target) if target.exists() else {}
        existing = existing or {}
        data = {}
        for i, line in enumerate((REPO / rel).read_text(encoding="utf-8").splitlines(), 1):
            for intent in re.findall(r"<!-- ([a-z0-9.-]+) -->", line):
                sha = blame_commit(rel, i)
                entry = dict(existing.get(intent) or {})
                entry["wording"] = commit_info(sha) if sha else {"commit": "uncommitted"}
                entry["probes"] = probe_of.get(intent, [])
                entry.setdefault("verdicts", {})
                entry.setdefault("notes", "")
                if summary:
                    for row in summary["intents"]:
                        if row["key"] == intent and row["surface"] == s["id"]:
                            entry["verdicts"][summary["run_id"]] = row["verdict"]
                data[intent] = entry
        header = "# 由 scripts/canary.py rationale 產生；wording 與 probes 會被覆寫，verdicts 與 notes 保留。\n"
        target.write_text(header + yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=120), encoding="utf-8")
        print("wrote   %s (%d intents)" % (target.relative_to(REPO), len(data)))
    return 0


# ── manual sheet ──

def cmd_manual_sheet(args):
    doc = probes_doc()
    lines = ["# Claude.ai 手動 canary", "",
             "由 `scripts/canary.py manual-sheet` 從 `canary/probes.yaml` 產生，不要手改。", "",
             "每個 probe 開一個新對話、原文貼上 prompt，把完整回覆存成 Markdown 檔後匯入：", "",
             "```sh", "scripts/canary.py import --run <run-id> --surface claude-ai --probe P01 --trial 1 --file reply.md",
             "scripts/canary.py grade --run <run-id>", "```", "",
             "預期行為只給判定參考，不要貼進對話。", ""]
    for p in doc["probes"]:
        if "claude-ai" not in p["surfaces"]:
            continue
        lines += ["## %s" % p["id"], "", "````text", (p.get("manual_prompt") or p["prompt"]).rstrip(), "````", "", "預期："]
        for c in p["checks"]:
            if c.get("judge"):
                lines.append("- `%s`：%s" % (check_key(c), c["judge"]))
            elif c.get("script"):
                lines.append("- `%s`：script `%s`" % (check_key(c), c["script"]["type"]))
        lines.append("")
    out = CANARY / "manual" / "claude-ai.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    print("wrote   %s" % out.relative_to(REPO))
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("precheck")
    r = sub.add_parser("run")
    r.add_argument("--pilot", action="store_true")
    r.add_argument("--probe", action="append")
    r.add_argument("--intent", action="append", help="only probes with a check on this intent")
    r.add_argument("--surface", action="append", choices=AUTO_SURFACES)
    r.add_argument("--trials", type=int)
    r.add_argument("--label")
    r.add_argument("--ref", default="main")
    r.add_argument("--resume", help="continue an existing run id; recorded calls are skipped")
    r.add_argument("--dry-run", action="store_true")
    r.add_argument("--no-grade", action="store_true")
    r.add_argument("--force", action="store_true")
    i = sub.add_parser("import")
    i.add_argument("--run", required=True)
    i.add_argument("--probe", required=True)
    i.add_argument("--surface", default="claude-ai")
    i.add_argument("--trial", type=int, default=1)
    i.add_argument("--file", required=True)
    i.add_argument("--model", default="unknown")
    g = sub.add_parser("grade")
    g.add_argument("--run", required=True)
    g.add_argument("--regrade", action="store_true", help="re-run script checks and the judge")
    g.add_argument("--scripts-only", action="store_true", help="re-run script checks, keep previous judge results (no model calls)")
    g.add_argument("--record", action="append", help="limit to these record names, e.g. P01__claude-code__t1")
    rb = sub.add_parser("rejudge-baseline")
    rb.add_argument("--label", default="rejudge-baseline")
    rb.add_argument("--add", action="append", metavar="RUN", help="also include every record of this run, e.g. a manual run")
    rb.add_argument("--dry-run", action="store_true")
    rp = sub.add_parser("report")
    rp.add_argument("--run", required=True)
    c = sub.add_parser("compare")
    c.add_argument("base")
    c.add_argument("head")
    c.add_argument("--probe", action="append", help="only intents checked by these probes in the head run")
    c.add_argument("--rejudge", action="store_true",
                   help="re-run the judge once on judge-only differences (paid); disagreement becomes UNVERIFIABLE")
    ra = sub.add_parser("rationale")
    ra.add_argument("--run")
    sub.add_parser("manual-sheet")
    args = ap.parse_args()
    handler = {"precheck": cmd_precheck, "run": cmd_run, "import": cmd_import, "grade": cmd_grade,
               "rejudge-baseline": cmd_rejudge_baseline,
               "report": cmd_report, "compare": cmd_compare, "rationale": cmd_rationale,
               "manual-sheet": cmd_manual_sheet}[args.cmd]
    sys.exit(handler(args) or 0)


if __name__ == "__main__":
    main()
