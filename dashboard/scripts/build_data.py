#!/usr/bin/env python3
"""把每日報告與建議卡彙整成 dashboard 頁面讀的 data/site/data.json。

輸入：data/reports/<日期>.md（來源健康度表）與 data/reports/<日期>-cards.json（建議卡，格式見 README）。
另讀 data/news/<日期>.json（news.py）、<日期>-verdicts.json（每日任務對熱門 skill 的判讀）
與 <日期>-zh.json（英文標題、摘要、描述的繁中翻譯），放在頂層 news。
輸出：data/site/data.json。只讀寫 dashboard/data/，不碰網路。
"""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SCHEMA_VERSION = 1
URGENCY = ["breaking", "new_model", "recommended", "fyi"]
CONFIDENCE = ["高", "中", "低"]
CARD_FIELDS = ["key", "urgency", "kind", "title", "source_ids", "evidence_source", "evidence_current",
               "intents", "reasoning", "suggested_change", "confidence", "would_be_wrong_if"]
OBS_FIELDS = ["key", "title", "source_ids", "evidence_source", "evidence_current", "reasoning"]
DATE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})(-cards\.json|\.md)$")
NEWS_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})(?:-(verdicts|zh))?\.json$")
NEWS_DAYS = 14
VERDICTS = ["可以試", "先觀察", "不建議"]


def parse_health(md):
    """讀 fetch.py render_report 產生的健康度表與報告時間。"""
    lines = md.splitlines()
    head = re.match(r"# A 層來源報告 (.+)$", lines[0]) if lines else None
    health, in_table = [], False
    for ln in lines:
        if ln.startswith("| 來源 |"):
            in_table = True
            continue
        if in_table:
            if not ln.startswith("|"):
                break
            cells = [c.strip() for c in ln.strip("|").split("|")]
            if set(cells[0]) <= {"-", " "}:
                continue
            src, status, streak, new, err = (cells + [""] * 5)[:5]
            health.append({"source": src, "status": status, "fail_streak": int(streak or 0),
                           "new": int(new or 0), "error": err})
    m = re.search(r"命中關鍵字的新項目（(\d+)／(\d+) 項", md)
    return {"report_time": head.group(1) if head else None, "health": health,
            "matched_items": int(m.group(1)) if m else 0, "new_items": int(m.group(2)) if m else 0}


def check_cards(doc, date):
    errs = []
    if doc.get("schema_version") != SCHEMA_VERSION:
        errs.append("schema_version 不是 %d" % SCHEMA_VERSION)
    if doc.get("date") != date:
        errs.append("date 與檔名不符")
    for c in doc.get("cards", []):
        miss = [f for f in CARD_FIELDS if f not in c]
        if miss:
            errs.append("card %s 缺欄位 %s" % (c.get("key"), ",".join(miss)))
        if c.get("urgency") not in URGENCY:
            errs.append("card %s 的 urgency 不在 %s" % (c.get("key"), URGENCY))
        if c.get("confidence") not in CONFIDENCE:
            errs.append("card %s 的 confidence 不在 %s" % (c.get("key"), CONFIDENCE))
        if c.get("urgency") == "new_model" and len(c.get("checklist", [])) < 3:
            errs.append("新 model 卡 %s 的 checklist 少於 3 項" % c.get("key"))
        if not str(c.get("evidence_current", "")).strip():
            errs.append("card %s 缺 evidence_current，應降為觀察" % c.get("key"))
    for o in doc.get("observations", []):
        miss = [f for f in OBS_FIELDS if f not in o]
        if miss:
            errs.append("observation %s 缺欄位 %s" % (o.get("key"), ",".join(miss)))
    return errs


def load_json(path, warnings, label):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except ValueError as e:
        warnings.append("%s 無法解析（%s）" % (label, e))
        return None


def build_news(today, warnings):
    """重大消息（B 層）：只供閱讀，不進 days、不產生建議卡。"""
    files = {}
    for p in sorted((DATA / "news").glob("*.json")) if (DATA / "news").is_dir() else []:
        m = NEWS_RE.match(p.name)
        if m:
            files.setdefault(m.group(1), {})[m.group(2) or "news"] = p
    since = (today - dt.timedelta(days=NEWS_DAYS - 1)).isoformat()
    days = []
    for date in sorted(files):
        if date < since or "news" not in files[date]:
            continue
        doc = load_json(files[date]["news"], warnings, "%s：news" % date)
        if doc is None:
            continue
        verdicts = {}
        if "verdicts" in files[date]:
            vd = load_json(files[date]["verdicts"], warnings, "%s：verdicts" % date) or {}
            ids = {s["id"] for s in doc.get("skills", [])}
            for v in vd.get("verdicts", []):
                if v.get("verdict") not in VERDICTS:
                    warnings.append("%s：verdict %s 不在 %s" % (date, v.get("id"), VERDICTS))
                elif v.get("id") not in ids:
                    warnings.append("%s：verdict %s 不在當天的熱門清單" % (date, v.get("id")))
                elif not v.get("reasons"):
                    warnings.append("%s：verdict %s 缺 reasons" % (date, v.get("id")))
                else:
                    verdicts[v["id"]] = v
        zh = {}
        if "zh" in files[date]:
            zh = load_json(files[date]["zh"], warnings, "%s：zh" % date) or {}
        tr_items, tr_skills = zh.get("items", {}), zh.get("skills", {})
        items = [dict(i, title_zh=tr_items.get(i["id"], {}).get("title"),
                      summary_zh=tr_items.get(i["id"], {}).get("summary")) for i in doc.get("items", [])]
        days.append({"date": date, "generated_at": doc.get("generated_at"),
                     "subscriptions": doc.get("subscriptions", {}),
                     "subscriptions_source": doc.get("subscriptions_source"),
                     "skipped_topics": doc.get("skipped_topics", []), "health": doc.get("health", []),
                     "items": items, "dropped_items": doc.get("dropped_items", []),
                     "skills": [dict(s, verdict=verdicts.get(s["id"]),
                                     description_zh=tr_skills.get(s["id"], {}).get("description"))
                                for s in doc.get("skills", [])],
                     "reading_load": doc.get("reading_load")})
    cfg = ROOT / "news.json"
    topics = json.loads(cfg.read_text(encoding="utf-8"))["topics"] if cfg.exists() else {}
    return {"schema_version": 1, "topics": topics, "days": days}


def build(days_back, today):
    files = {}
    for p in sorted((DATA / "reports").glob("*")):
        m = DATE_RE.match(p.name)
        if m:
            files.setdefault(m.group(1), {})[m.group(2)] = p
    since = (today - dt.timedelta(days=days_back - 1)).isoformat()
    days, warnings, seen = [], [], {}
    for date in sorted(files):
        f = files[date]
        day = {"date": date, "report": f[".md"].name if ".md" in f else None,
               "report_time": None, "health": [], "matched_items": 0, "new_items": 0,
               "has_cards": "-cards.json" in f, "summary": None, "cards": [], "observations": [], "notes": []}
        if ".md" in f:
            day.update(parse_health(f[".md"].read_text(encoding="utf-8")))
        if "-cards.json" in f:
            try:
                doc = json.loads(f["-cards.json"].read_text(encoding="utf-8"))
            except ValueError as e:
                warnings.append("%s：cards.json 無法解析（%s）" % (date, e))
                doc = None
            if doc is not None:
                errs = check_cards(doc, date)
                warnings += ["%s：%s" % (date, e) for e in errs]
                day["summary"] = doc.get("summary")
                day["notes"] = doc.get("notes", [])
                for kind in ("cards", "observations"):
                    for entry in doc.get(kind, []):
                        dates = seen.setdefault(entry.get("key"), [])
                        dates.append(date)
                        day[kind].append(dict(entry, day_n=len(dates), first_seen=dates[0]))
                day["cards"].sort(key=lambda c: URGENCY.index(c["urgency"]) if c.get("urgency") in URGENCY else 9)
        if date >= since:
            days.append(day)
    news = build_news(today, warnings)
    return {"schema_version": SCHEMA_VERSION,
            "generated_at": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
            "days": days, "news": news, "warnings": warnings}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--days", type=int, default=60, help="輸出最近幾天（預設 60）")
    ap.add_argument("--out", type=Path, default=DATA / "site" / "data.json")
    args = ap.parse_args()
    out = build(args.days, dt.date.today())
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    n_cards = sum(len(d["cards"]) for d in out["days"])
    n_news = sum(len(d["items"]) + len(d["skills"]) for d in out["news"]["days"])
    print("wrote   %s（%d 天，%d 張建議卡，%d 則重大消息）" % (args.out, len(out["days"]), n_cards, n_news))
    for w in out["warnings"]:
        print("warn    %s" % w)
    return 1 if out["warnings"] else 0


if __name__ == "__main__":
    sys.exit(main())
