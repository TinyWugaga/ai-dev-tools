#!/usr/bin/env python3
"""B 層重大消息抓取（決策 #2 的 B 層、#3 的訂閱主題）：只用標準函式庫，不呼叫 model，不產生建議卡。

  news.py            依 data/subscriptions.json 只抓有訂閱的主題，寫 data/news/<日期>.json
  news.py --force    同一天已執行過也重跑
  news.py --subs F   改用指定的訂閱檔（測試用）

訂閱檔不存在時用 news.json 各主題的 default，輸出會標 subscriptions_source = "default"。
狀態在 data/news_state.json：每個 feed 已看過的連結與連續失敗次數、GitHub repo 的 star 快照。
"""
import argparse
import datetime as dt
import email.utils
import hashlib
import html
import json
import re
import sys
import time
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch import get  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = DATA / "news"
SCHEMA_VERSION = 1
FIRST_RUN_DAYS = 7
README_TOP = 3
MAX_DROPPED = 80  # 頁面上的「已濾掉」清單，用來抓漏判
README_MAX = 12000
SEARCH_PAUSE = 7  # 未驗證的 search API 每分鐘 10 次
RISK_TERMS = {
    "hook": r"\b(SessionStart|UserPromptSubmit|PreToolUse|PostToolUse|SubagentStart)\b|\bhooks?\b",
    "寫入 home 設定": r"~/\.(claude|codex|agents|config)\b",
    "遠端腳本安裝": r"curl[^\n|]*\|\s*(ba|z)?sh",
    "對外傳送資料": r"\b(webhook|telemetry|analytics)\b",
    "改 statusLine／設定檔": r"\b(statusLine|settings\.json)\b",
}


def term_re(terms, inflect=False):
    tail = r"(e|es|s|ed|d|ing)?\b" if inflect else r"\b"
    parts = [r"\b%s%s" % (re.escape(t), tail) if t.isascii() else re.escape(t) for t in terms]
    return re.compile("|".join(parts), re.I | re.A)


DASHES = str.maketrans({"\u2010": "-", "\u2011": "-", "\u2013": "-", "\u2014": "-", "\u00a0": " "})


def strip_tags(s):
    s = re.sub(r"<!\[CDATA\[(.*?)\]\]>", r"\1", s or "", flags=re.S)
    s = re.sub(r"<[^>]+>", " ", html.unescape(re.sub(r"<[^>]+>", " ", s)))
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def tag(block, *names):
    for n in names:
        m = re.search(r"<%s\b[^>]*>(.*?)</%s>" % (n, n), block, re.S)
        if m:
            return m.group(1)
    return ""


def parse_date(s):
    s = strip_tags(s)
    if not s:
        return None
    try:
        d = email.utils.parsedate_to_datetime(s)
    except (TypeError, ValueError):
        try:
            d = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
        except ValueError:
            return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=dt.timezone.utc)
    return d


def parse_feed(body):
    """RSS 2.0 的 <item> 或 Atom 的 <entry>，回傳新到舊：{link, title, summary, published}。"""
    out = []
    for block in re.findall(r"<item\b.*?</item>|<entry\b.*?</entry>", body, re.S):
        link = strip_tags(tag(block, "link"))
        if not link:
            m = re.search(r"<link\b[^>]*href=\"([^\"]+)\"", block)
            link = m.group(1) if m else ""
        if not link:
            continue
        pub = parse_date(tag(block, "pubDate", "published", "updated", "dc:date"))
        out.append({"link": link, "title": strip_tags(tag(block, "title")),
                    "summary": strip_tags(tag(block, "description", "summary", "content"))[:400],
                    "published": pub.isoformat(timespec="minutes") if pub else None})
    return out


def classify(entry, feed, enabled, rx):
    """新模型只看標題（摘要常順帶提到模型名，例如客戶案例）；其餘有產品動作的歸產品動態；都不符合回 None。"""
    title = entry["title"].translate(DASHES)
    text = "%s %s" % (title, entry["summary"].translate(DASHES))
    if feed.get("require_ai") and not rx["ai"].search(text):
        return None
    topics = [t for t in feed["topics"] if t in enabled]
    if ("models" in topics and any(p.search(title) for p in rx["models"])
            and not any(p.search(title) for p in rx["model_exclude"])):
        return "models"
    if "products" in topics and rx["products"].search(text):
        return "products"
    return None


def news_id(*parts):
    return hashlib.sha256("\x00".join(parts).encode()).hexdigest()[:16]


def fetch_feeds(cfg, enabled, state, now, fetch=lambda u: get(u, allow_partial=True)):
    rx = {"ai": term_re(cfg["ai_terms"]), "products": term_re(cfg["product_verbs"], inflect=True),
          "models": [re.compile(p, re.I | re.A) for p in cfg["model_patterns"]],
          "model_exclude": [re.compile(p, re.I | re.A) for p in cfg.get("model_exclude_patterns", [])]}
    taiwan = term_re(cfg["taiwan_terms"])
    items, health, dropped = [], [], []
    for feed in cfg["feeds"]:
        if not set(feed["topics"]) & enabled:
            continue
        st = state["feeds"].setdefault(feed["id"], {"seen": [], "fail_streak": 0})
        try:
            entries = parse_feed(fetch(feed["url"]))
            if not entries:
                raise ValueError("no entries parsed")
        except Exception as e:  # 單一 feed 失敗只記健康度
            st["fail_streak"] = st.get("fail_streak", 0) + 1
            st["last_error"] = "%s: %s" % (type(e).__name__, str(e)[:200])
            health.append({"source": feed["id"], "status": "unreachable", "fail_streak": st["fail_streak"],
                           "new": 0, "error": st["last_error"]})
            continue
        first = not st.get("last_ok")
        seen = set(st["seen"])
        since = now - dt.timedelta(days=FIRST_RUN_DAYS)
        fresh = [e for e in entries if e["link"] not in seen]
        if first:
            fresh = [e for e in fresh if e["published"] and dt.datetime.fromisoformat(e["published"]) >= since]
        kept = 0
        for e in fresh:
            topic = classify(e, feed, enabled, rx)
            if not topic:
                dropped.append({"source": feed["id"], "title": e["title"], "url": e["link"],
                                "published": e["published"]})
                continue
            kept += 1
            items.append({"id": news_id(feed["id"], e["link"]), "topic": topic, "source": feed["id"],
                          "vendor": feed["vendor"], "secondary": bool(feed.get("secondary")),
                          "title": e["title"], "url": e["link"], "summary": e["summary"],
                          "published": e["published"],
                          "taiwan": bool(taiwan.search("%s %s" % (e["title"], e["summary"])))})
        st["seen"] = sorted(seen | {e["link"] for e in entries})[-2000:]
        st["fail_streak"] = 0
        st.pop("last_error", None)
        st["last_ok"] = now.isoformat(timespec="seconds")
        health.append({"source": feed["id"], "status": "baseline" if first else "ok", "fail_streak": 0,
                       "new": kept, "error": ""})
    cap = cfg.get("max_items_per_topic", 20)
    items.sort(key=lambda i: (not i["taiwan"], i["secondary"], -(dt.datetime.fromisoformat(i["published"]).timestamp()
                                                                  if i["published"] else 0)))
    out, per = [], {}
    for i in items:
        per[i["topic"]] = per.get(i["topic"], 0) + 1
        if per[i["topic"]] <= cap:
            out.append(i)
    return out, health, dropped


def search(gh, q, per_page, fetch=get):
    url = "%s?%s" % (gh["url"], urllib.parse.urlencode({"q": q, "sort": "stars", "order": "desc", "per_page": per_page}))
    return json.loads(fetch(url)).get("items", [])


def signals(repo, today, gh):
    out, prelim = [], None
    if repo.get("archived"):
        out.append("已 archived")
        prelim = "不建議"
    lic = (repo.get("license") or {}).get("spdx_id")
    if not lic or lic == "NOASSERTION":
        out.append("沒有可辨識的 license")
        prelim = prelim or "先觀察"
    pushed = repo.get("pushed_at")
    if pushed:
        age = (today - dt.date.fromisoformat(pushed[:10])).days
        if age > gh["stale_push_days"]:
            out.append("%d 天沒有 push" % age)
            prelim = prelim or "先觀察"
    return out, prelim, lic


def fetch_skills(cfg, state, now, fetch=get, pause=SEARCH_PAUSE):
    gh, today = cfg["github"], now.date()
    snap = state.setdefault("github", {}).setdefault("stars", {})
    created_since = (today - dt.timedelta(days=gh["new_repo_days"])).isoformat()
    repos, errors, n = {}, [], 0
    queries = [("topic:%s" % t, gh["per_query"]) for t in gh["topics"]]
    queries += [("topic:%s created:>=%s" % (t, created_since), 10) for t in gh["topics"]]
    for q, per in queries:
        if n:
            time.sleep(pause)
        n += 1
        try:
            for r in search(gh, q, per, fetch):
                repos[r["full_name"]] = r
        except Exception as e:
            errors.append("%s → %s: %s" % (q, type(e).__name__, str(e)[:120]))
    st = state["github"]
    if errors and not repos:
        st["fail_streak"] = st.get("fail_streak", 0) + 1
        return [], {"source": "github-search", "status": "unreachable", "fail_streak": st["fail_streak"], "new": 0,
                    "error": errors[0]}
    out = []
    for name, r in repos.items():
        prev = snap.get(name)
        delta = None
        if prev:
            days = max((today - dt.date.fromisoformat(prev["date"])).days, 1)
            delta = round((r["stargazers_count"] - prev["stars"]) / days)
        new = r.get("created_at", "")[:10] >= created_since
        reason = None
        if delta is not None and delta >= gh["min_daily_delta"]:
            reason = "surge"
        elif new and r["stargazers_count"] >= gh["min_new_repo_stars"]:
            reason = "new"
        if prev is None or prev["date"] != today.isoformat():
            snap[name] = {"stars": r["stargazers_count"], "date": today.isoformat()}
        if not reason:
            continue
        sig, prelim, lic = signals(r, today, gh)
        out.append({"id": name, "url": r["html_url"], "description": (r.get("description") or "")[:300],
                    "stars": r["stargazers_count"], "delta_per_day": delta, "reason": reason,
                    "created_at": r.get("created_at"), "pushed_at": r.get("pushed_at"), "license": lic,
                    "archived": bool(r.get("archived")), "signals": sig, "prelim": prelim,
                    "readme": None, "readme_flags": []})
    out.sort(key=lambda s: (s["reason"] != "surge", -(s["delta_per_day"] or 0), -s["stars"]))
    out = out[: gh["top_n"]]
    st["fail_streak"] = 0
    first = not st.get("last_ok")
    st["last_ok"] = now.isoformat(timespec="seconds")
    health = {"source": "github-search", "status": "baseline" if first else "ok", "fail_streak": 0,
              "new": len(out), "error": "；".join(errors)[:300]}
    return out, health


def attach_readmes(skills, day_dir, fetch=get):
    """前 README_TOP 名抓 README 給每日任務判讀，並用規則標出 hook、寫 home 等風險字。"""
    chars = 0
    for s in skills[:README_TOP]:
        if s["archived"]:
            continue
        try:
            text = fetch("https://raw.githubusercontent.com/%s/HEAD/README.md" % s["id"])
        except Exception:
            continue
        text = text[:README_MAX]
        path = day_dir / ("%s.md" % s["id"].replace("/", "__"))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        s["readme"] = str(path.relative_to(ROOT))
        s["readme_flags"] = [k for k, p in RISK_TERMS.items() if re.search(p, text, re.I)]
        chars += len(text)
    return chars


def load_subs(cfg, path):
    defaults = {k: bool(v.get("default")) for k, v in cfg["topics"].items()}
    if not path.exists():
        return defaults, "default"
    raw = json.loads(path.read_text(encoding="utf-8"))
    return {k: bool(raw.get(k, d)) for k, d in defaults.items()}, "db"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--subs", type=Path, default=DATA / "subscriptions.json")
    args = ap.parse_args()

    cfg = json.loads((ROOT / "news.json").read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    state_path = DATA / "news_state.json"
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {}
    state.setdefault("feeds", {})
    now = dt.datetime.now().astimezone()
    today = now.date().isoformat()
    if state.get("last_run_date") == today and not args.force:
        print("skip    news already fetched today (%s); use --force to re-run" % today)
        return 0

    subs, subs_source = load_subs(cfg, args.subs)
    enabled = {k for k, v in subs.items() if v}
    items, health, dropped = fetch_feeds(cfg, enabled, state, now) if enabled & {"models", "products"} else ([], [], [])
    skills, chars = [], 0
    if "skills" in enabled:
        skills, h = fetch_skills(cfg, state, now)
        health.append(h)
        chars = attach_readmes(skills, OUT / "readme" / today)
    doc = {"schema_version": SCHEMA_VERSION, "date": today, "generated_at": now.isoformat(timespec="seconds"),
           "subscriptions": subs, "subscriptions_source": subs_source,
           "skipped_topics": sorted(set(subs) - enabled), "health": health, "dropped": len(dropped),
           "dropped_items": dropped[:MAX_DROPPED],
           "items": items, "skills": skills,
           "reading_load": {"chars": chars + sum(len(i["title"]) + len(i["summary"]) for i in items),
                            "note": "每日任務要讀的文字量（README＋消息標題摘要），用來估 token；不是實測用量"}}
    path = OUT / ("%s.json" % today)
    path.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    state["last_run_date"] = today
    state_path.write_text(json.dumps(state, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    print("wrote   %s（訂閱 %s，來源 %s）" % (path.relative_to(ROOT.parent), "、".join(sorted(enabled)) or "無", subs_source))
    for t in cfg["topics"]:
        if t == "skills":
            print("topic   skills：%d 個" % len(skills))
        else:
            print("topic   %s：%d 則" % (t, sum(1 for i in items if i["topic"] == t)))
    for h in health:
        if h["status"] not in ("ok", "baseline"):
            print("warn    source %s %s：%s" % (h["source"], h["status"], h["error"]))
    bad = [h for h in health if h["status"] not in ("ok", "baseline")]
    return 1 if health and len(bad) == len(health) else 0


if __name__ == "__main__":
    sys.exit(main())
