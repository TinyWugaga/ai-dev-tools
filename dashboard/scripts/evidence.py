#!/usr/bin/env python3
"""建議卡的 evidence_current（決策 #4）：在 ai-dev-tools 的規範檔找詞，回傳 檔案:行號、intent id 與原文。

  evidence.py TERM [TERM ...]          搜 repo 內規範檔（帶 intent id）
  evidence.py --home TERM [TERM ...]   另外唯讀搜 home 端部署檔（~/.claude/CLAUDE.md、~/.claude/rules/ai-dev-models.md、~/.codex/AGENTS.md、~/.codex/config.toml）
  evidence.py --json ...               輸出 JSON

home 端副本已去掉 intent id，所以 intent id 以 repo 檔為準；home 端只用來確認實際部署內容。
"""
import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
REPO_FILES = ["surfaces/claude-code/CLAUDE.md", "surfaces/codex/AGENTS.md", "surfaces/claude-ai/preferences.md",
              "CLAUDE.md", "AGENTS.md", "intents.yaml", "surfaces.yaml", "deps.yaml",
              "canary/probes.yaml", "scripts/canary.py", "scripts/deploy.sh"]
HOME_FILES = ["~/.claude/CLAUDE.md", "~/.claude/rules/ai-dev-models.md", "~/.codex/AGENTS.md", "~/.codex/config.toml"]
TAG = re.compile(r"<!-- ([a-z0-9.-]+) -->\s*$")


def intent_of(rel, lines, idx):
    m = TAG.search(lines[idx])
    if m:
        return m.group(1)
    if rel.endswith(".md"):
        for j in range(idx + 1, min(idx + 4, len(lines))):  # 多行規則：id 標在最後一行
            if not lines[j].startswith((" ", "\t")):
                break
            m = TAG.search(lines[j])
            if m:
                return m.group(1)
    if rel in ("intents.yaml", "deps.yaml", "surfaces.yaml"):
        for j in range(idx, -1, -1):
            m = re.match(r"^- (?:id|name): (\S+)", lines[j])
            if m:
                return ("" if rel == "intents.yaml" else rel.split(".")[0] + ":") + m.group(1)
    return None


def search(paths, terms, base):
    hits = []
    for p in paths:
        path = Path(p).expanduser() if p.startswith("~") else base / p
        if not path.is_file():
            continue
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        for i, line in enumerate(lines):
            found = [t for t in terms if t.lower() in line.lower()]
            if found:
                hits.append({"file": p, "line": i + 1, "intent": intent_of(p, lines, i) if not p.startswith("~") else None,
                             "terms": found, "text": TAG.sub("", line).strip()[:240]})
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("terms", nargs="+")
    ap.add_argument("--home", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    hits = search(REPO_FILES, a.terms, REPO)
    if a.home:
        hits += search(HOME_FILES, a.terms, REPO)
    if a.json:
        print(json.dumps(hits, ensure_ascii=False, indent=1))
    else:
        for h in hits:
            print("%s:%d  %s  %s" % (h["file"], h["line"], h["intent"] or "-", h["text"]))
        if not hits:
            print("（目前不存在）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
