#!/usr/bin/env python3
"""A 層抓取與 diff（決策 #2、#3）：不呼叫 model，只用標準函式庫。

  fetch.py            抓 sources.json 的每個來源，新項目附加到 data/items.jsonl，寫 data/reports/<日期>.md
  fetch.py --force    同一天已執行過也重跑
  fetch.py --only ID  只跑指定來源（可重複）

狀態在 data/state.json：每個來源已看過的 key、連續失敗次數。第一次看到某來源時只建立基準，
只有設定了 bootstrap_since／bootstrap_emit 的來源會把最新幾筆當成新項目輸出。
"""
import argparse
import datetime as dt
import hashlib
import html
import http.client
import json
import re
import socket
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parent
DATA = ROOT / "data"
SCHEMA_VERSION = 1
UA = "ai-update-dashboard/0.1 (+local script)"
MAX_MATCHES = 8
STALE_DAYS = 90


RETRY_DELAYS = (5, 15, 30)


class FetchError(Exception):
    """重試用完仍失敗；訊息帶診斷：原始錯誤、嘗試次數、最後一次收到的 bytes、總耗時、是否走 proxy。"""


def _retryable(e):
    if isinstance(e, urllib.error.HTTPError):
        return False
    return isinstance(e, (http.client.IncompleteRead, ConnectionError, TimeoutError, socket.timeout,
                          urllib.error.URLError))


def get(url, timeout=30, allow_partial=False, delays=RETRY_DELAYS, sleep=time.sleep, opener=None):
    """傳輸中斷（IncompleteRead、連線重置、逾時）依 delays 間隔重試；allow_partial 時最後一次改用已收到的部分。"""
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    opener = opener or urllib.request.urlopen
    start = time.monotonic()
    for n in range(len(delays) + 1):
        try:
            with opener(req, timeout=timeout) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:
            if not _retryable(e):
                raise
            if n < len(delays):
                sleep(delays[n])
                continue
            partial = getattr(e, "partial", None) or b""
            if allow_partial and partial:
                return partial.decode("utf-8", "replace")
            scheme = urllib.parse.urlsplit(url).scheme
            proxy = "yes" if urllib.request.getproxies().get(scheme) else "no"
            raise FetchError("%s after %d attempts (%d bytes, %.1fs, proxy=%s): %s" % (
                type(e).__name__, n + 1, len(partial), time.monotonic() - start, proxy, str(e)[:120])) from e


def bullets(text):
    return [l.strip()[1:].strip() for l in text.splitlines() if l.strip().startswith(("-", "*"))]


def match_lines(lines, keywords, verbs=None):
    """verbs 有值時，只有以這些動詞開頭的行算命中；其餘命中行（多為 Fixed／Improved）只計數。"""
    out, terms, minor = [], set(), 0
    for l in lines:
        hit = [k for k in keywords if k.lower() in l.lower()]
        if not hit:
            continue
        if verbs and not l.startswith(tuple(verbs)):
            minor += 1
            continue
        terms.update(hit)
        if len(out) < MAX_MATCHES:
            out.append(l[:300])
    return out, sorted(terms), minor


def split_headings(text, level):
    pat = re.compile(r"^%s (.+)$" % ("#" * level), re.M)
    heads = list(pat.finditer(text))
    for i, m in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        yield m.group(1).strip(), text[m.end():end]


def extract(src, body, keywords):
    """回傳新到舊的 entries：{key, title, url, lines}。"""
    kind = src["kind"]
    if kind == "changelog":
        return [{"key": h, "title": "Claude Code " + h, "url": src["url"], "lines": bullets(b)}
                for h, b in split_headings(body, 2)]
    if kind == "md_dated":
        return [{"key": h, "title": h, "url": src["url"].removesuffix(".md"), "lines": bullets(b)}
                for h, b in split_headings(body, 3)]
    if kind == "model_ids":
        ids = sorted(set(re.findall(r"\bclaude-(?:fable|opus|sonnet|haiku)-[0-9][0-9a-z-]*[0-9a-z]", body)))
        return [{"key": i, "title": i, "url": src["url"].removesuffix(".md"), "lines": []} for i in ids]
    if kind == "link_set":
        seen, out = set(), []
        for p in re.findall(src["pattern"], body):
            if p not in seen:
                seen.add(p)
                out.append({"key": p, "title": p.rsplit("/", 1)[-1], "url": src.get("base", "") + p, "lines": []})
        return out
    if kind == "rss":
        out = []
        for item in re.findall(r"<item>(.*?)</item>", body, re.S):
            link = re.search(r"<link>(.*?)</link>", item, re.S)
            title = re.search(r"<title>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</title>", item, re.S)
            if link:
                out.append({"key": link.group(1).strip(), "title": html.unescape(title.group(1).strip()) if title else "",
                            "url": link.group(1).strip(), "lines": []})
        return out
    if kind == "gh_releases":
        rels = json.loads(body) if isinstance(body, str) else body
        return [{"key": r["tag_name"], "title": r.get("name") or r["tag_name"], "url": r.get("html_url", ""),
                 "lines": bullets(r.get("body") or "")}
                for r in rels if not r.get("prerelease") and not r.get("draft")]
    raise ValueError("unknown kind: " + kind)


def page_url(url, per_page, page):
    u = urllib.parse.urlsplit(url)
    q = dict(urllib.parse.parse_qsl(u.query))
    q.update(per_page=str(per_page), page=str(page))
    return urllib.parse.urlunsplit(u._replace(query=urllib.parse.urlencode(q)))


def fetch_gh_releases(src, seen, fetch=None):
    """分頁抓 releases：每頁小（assets 清單讓單筆可達數百 KB），翻到已看過的正式版、
    或首次執行湊滿 bootstrap 筆數就停；prerelease 洗版時靠翻頁找到正式版。"""
    fetch = fetch or get
    per_page, max_pages = src.get("per_page", 5), src.get("max_pages", 10)
    want = max(src.get("bootstrap_emit", 0), 1)
    rels = []
    for page in range(1, max_pages + 1):
        batch = json.loads(fetch(page_url(src["url"], per_page, page)))
        rels += batch
        stable = [r["tag_name"] for r in rels if not r.get("prerelease") and not r.get("draft")]
        if len(batch) < per_page or (seen and seen & set(stable)) or (not seen and len(stable) >= want):
            break
    return rels


def bootstrap_new(src, entries):
    if "bootstrap_since" in src:
        out = []
        for e in entries:
            if e["key"] == src["bootstrap_since"]:
                return out
            out.append(e)
        return out
    return entries[: src.get("bootstrap_emit", 0)]


def item_id(source, key):
    return hashlib.sha256(("%s\x00%s" % (source, key)).encode()).hexdigest()[:16]


def stale_facts(today):
    text = (REPO / "surfaces.yaml").read_text(encoding="utf-8")
    out, current = [], None
    for line in text.splitlines():
        m = re.match(r"^- id: (\S+)", line)
        if m:
            current = m.group(1)
        m = re.search(r"checked: (\d{4}-\d{2}-\d{2})", line)
        if m and current:
            age = (today - dt.date.fromisoformat(m.group(1))).days
            if age > STALE_DAYS:
                out.append((current, m.group(1), age))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--only", action="append")
    args = ap.parse_args()

    cfg = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
    DATA.mkdir(exist_ok=True)
    (DATA / "reports").mkdir(exist_ok=True)
    state_path = DATA / "state.json"
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {"sources": {}}
    now = dt.datetime.now().astimezone()
    today = now.date()
    if state.get("last_run_date") == today.isoformat() and not args.force and not args.only:
        print("skip    already checked today (%s); use --force to re-run" % today)
        return 0

    new_items, health, lineup = [], [], []
    for src in cfg["sources"]:
        if args.only and src["id"] not in args.only:
            continue
        st = state["sources"].setdefault(src["id"], {"seen": [], "fail_streak": 0})
        try:
            if src["kind"] == "gh_releases":
                body = fetch_gh_releases(src, set(st["seen"]) if st.get("last_ok") else set())
            else:
                body = get(src["url"], allow_partial=src["kind"] == "rss")
            entries = extract(src, body, cfg["keywords"])
        except Exception as e:  # 來源失敗不中斷其他來源（決策「來源健康度」）
            st["fail_streak"] = st.get("fail_streak", 0) + 1
            st["last_error"] = "%s: %s" % (type(e).__name__, str(e)[:200])
            health.append((src["id"], "unreachable", st["fail_streak"], st["last_error"], 0))
            continue
        first = not st.get("last_ok")
        seen = set(st["seen"])
        fresh = bootstrap_new(src, entries) if first else [e for e in entries if e["key"] not in seen]
        if not entries:
            st["fail_streak"] = st.get("fail_streak", 0) + 1
            st["last_error"] = "no entries parsed"
            health.append((src["id"], "empty", st["fail_streak"], st["last_error"], 0))
            continue
        for e in fresh:
            matches, terms, minor = match_lines(e["lines"], cfg["keywords"],
                                                cfg.get("change_verbs") if src.get("verb_filter") else None)
            new_items.append({
                "schema_version": SCHEMA_VERSION, "id": item_id(src["id"], e["key"]), "source": src["id"],
                "key": e["key"], "title": e["title"], "url": e["url"], "surfaces": src.get("surfaces", []),
                "fetched_at": now.isoformat(timespec="seconds"), "lines_total": len(e["lines"]),
                "match_terms": terms, "matches": matches, "minor_hits": minor, "bootstrap": first,
            })
        if src["kind"] == "model_ids":
            lineup = [e["key"] for e in entries]
        st["seen"] = sorted(seen | {e["key"] for e in entries})
        st["fail_streak"] = 0
        st.pop("last_error", None)
        st["last_ok"] = now.isoformat(timespec="seconds")
        health.append((src["id"], "baseline" if first else "ok", 0, "", len(fresh)))

    with (DATA / "items.jsonl").open("a", encoding="utf-8") as f:
        for it in new_items:
            f.write(json.dumps(it, ensure_ascii=False) + "\n")
    if not args.only:
        state["last_run_date"] = today.isoformat()
    state_path.write_text(json.dumps(state, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    report = render_report(now, health, new_items, lineup, stale_facts(today))
    path = DATA / "reports" / ("%s.md" % today.isoformat())
    path.write_text(report, encoding="utf-8")
    print(report)
    print("wrote   %s" % path.relative_to(REPO))
    bad = [h[0] for h in health if h[1] not in ("ok", "baseline")]
    for sid in bad:
        print("warn    source %s unhealthy (see report)" % sid)
    # 單一來源失敗只記在健康度表，不讓排程判成整體失敗；全部來源都失敗（多半是網路或 sandbox）才回 1。
    return 1 if health and len(bad) == len(health) else 0


def render_report(now, health, items, lineup, stale):
    out = ["# A 層來源報告 %s" % now.strftime("%Y-%m-%d %H:%M %z"), "", "## 來源健康度", "",
           "| 來源 | 狀態 | 連續失敗 | 新項目 | 錯誤 |", "| --- | --- | --- | --- | --- |"]
    for sid, status, streak, err, n in health:
        out.append("| %s | %s | %s | %s | %s |" % (sid, status, streak or "", n, err.replace("|", "/")))
    relevant = [i for i in items if i["match_terms"]]
    n_lines = sum(len(i["matches"]) for i in relevant)
    out += ["", "## 命中關鍵字的新項目（%d／%d 項，%d 行）" % (len(relevant), len(items), n_lines), ""]
    for i in relevant:
        out.append("- **%s** `%s`（%s）：%s" % (i["title"], i["id"], i["source"], "、".join(i["match_terms"])))
        out += ["    - %s" % m for m in i["matches"]]
    minor = sum(i.get("minor_hits", 0) for i in items)
    if minor:
        out += ["", "另有 %d 行命中關鍵字但屬修正或改善（Fixed／Improved 等），只計數不列出。" % minor]
    other = [i for i in items if not i["match_terms"]]
    if other:
        out += ["", "## 未命中關鍵字的新項目（%d）" % len(other), ""]
        out += ["- %s（%s） %s" % (i["title"], i["source"], i["url"]) for i in other]
    if lineup:
        out += ["", "## 目前 Claude 模型 id", "", ", ".join("`%s`" % m for m in lineup)]
    out += ["", "## surfaces.yaml 超過 %d 天未查證的事實" % STALE_DAYS, ""]
    out += ["- %s：checked %s（%d 天）" % s for s in stale] or ["- 無"]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    sys.exit(main())
