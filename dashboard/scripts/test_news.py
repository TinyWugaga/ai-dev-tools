#!/usr/bin/env python3
"""news.py 的離線測試：python3 dashboard/scripts/test_news.py"""
import datetime as dt
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import news  # noqa: E402

CFG = json.loads((news.ROOT / "news.json").read_text(encoding="utf-8"))
NOW = dt.datetime(2026, 12, 10, 12, tzinfo=dt.timezone.utc)

RSS = """<rss><channel>
<item><title><![CDATA[Introducing Gemini 4 Pro]]></title><link>https://blog.google/a</link>
<description>&lt;p&gt;Our newest model&lt;/p&gt;</description><pubDate>Tue, 09 Dec 2026 10:00:00 GMT</pubDate></item>
<item><title>Muse 正式開放台灣使用者</title><link>https://blog.google/b</link>
<description>Meta AI 助理上線</description><pubDate>Wed, 10 Dec 2026 01:00:00 GMT</pubDate></item>
<item><title>Our 2026 sustainability report</title><link>https://blog.google/c</link>
<pubDate>Wed, 10 Dec 2026 02:00:00 GMT</pubDate></item>
<item><title>Gemini 1 retrospective</title><link>https://blog.google/old</link>
<pubDate>Mon, 01 Sep 2026 02:00:00 GMT</pubDate></item>
</channel></rss>"""

ATOM = """<feed><entry><title>Copilot now available in more regions</title>
<link rel="alternate" href="https://example.com/x"/><updated>2026-12-09T08:00:00Z</updated>
<summary>Rolling out today</summary></entry></feed>"""


def repo(name, stars, created="2026-01-01T00:00:00Z", **kw):
    r = {"full_name": name, "html_url": "https://github.com/" + name, "stargazers_count": stars,
         "created_at": created, "pushed_at": "2026-12-09T00:00:00Z", "license": {"spdx_id": "MIT"},
         "archived": False, "description": "d"}
    r.update(kw)
    return r


class FeedTest(unittest.TestCase):
    def test_parse_rss_and_atom(self):
        rss = news.parse_feed(RSS)
        self.assertEqual(rss[0]["title"], "Introducing Gemini 4 Pro")
        self.assertEqual(rss[0]["summary"], "Our newest model")
        self.assertEqual(rss[0]["published"][:10], "2026-12-09")
        atom = news.parse_feed(ATOM)
        self.assertEqual(atom[0]["link"], "https://example.com/x")

    def run_feeds(self, enabled, body=RSS, state=None, feed=None):
        cfg = dict(CFG, feeds=[feed or {"id": "f", "url": "u", "vendor": "V", "topics": ["models", "products"]}])
        state = state or {"feeds": {}}
        return news.fetch_feeds(cfg, set(enabled), state, NOW, fetch=lambda u: body), state

    def test_classify_first_run_window_and_taiwan_first(self):
        (items, health, dropped), _ = self.run_feeds({"models", "products"})
        self.assertEqual([i["topic"] for i in items], ["products", "models"])
        self.assertTrue(items[0]["taiwan"])
        self.assertEqual(len(dropped), 1)  # sustainability report；九月那則在首跑窗外，不計
        self.assertEqual(health[0]["status"], "baseline")

    def test_unsubscribed_topic_not_emitted(self):
        (items, _, _), _ = self.run_feeds({"products"})
        self.assertEqual({i["topic"] for i in items}, {"products"})

    def test_feed_skipped_when_no_topic_enabled(self):
        calls = []
        cfg = dict(CFG, feeds=[{"id": "f", "url": "u", "vendor": "V", "topics": ["models"]}])
        news.fetch_feeds(cfg, {"skills"}, {"feeds": {}}, NOW, fetch=lambda u: calls.append(u) or RSS)
        self.assertEqual(calls, [])

    def test_seen_links_not_repeated(self):
        _, state = self.run_feeds({"models", "products"})
        (items, health, _), _ = self.run_feeds({"models", "products"}, state=state)
        self.assertEqual(items, [])
        self.assertEqual(health[0]["status"], "ok")

    def test_model_name_in_summary_only_is_not_a_model_launch(self):
        body = ("<rss><item><title>Perplexity builds AI search with Codex</title><link>l</link>"
                "<description>Users complete tasks with GPT-6 Astra.</description>"
                "<pubDate>Wed, 10 Dec 2026 01:00:00 GMT</pubDate></item></rss>")
        (items, _, dropped), _ = self.run_feeds({"models", "products"}, body=body)
        self.assertEqual((items, len(dropped)), ([], 1))

    def test_product_model_names_and_casual_verbs(self):
        body = ("<rss><item><title>Nano Banana 3 comes to Search</title><link>a</link>"
                "<pubDate>Wed, 10 Dec 2026 01:00:00 GMT</pubDate></item>"
                "<item><title>Gemini app brings image layers</title><link>b</link>"
                "<pubDate>Wed, 10 Dec 2026 01:00:00 GMT</pubDate></item></rss>")
        (items, _, dropped), _ = self.run_feeds({"models", "products"}, body=body)
        self.assertEqual([i["topic"] for i in items], ["models", "products"])
        self.assertEqual(dropped, [])

    def test_customer_story_with_model_name_is_not_a_model_launch(self):
        body = ("<rss><item><title>How Mozilla used GPT-6 Cyber to harden Firefox</title><link>a</link>"
                "<pubDate>Wed, 10 Dec 2026 01:00:00 GMT</pubDate></item>"
                "<item><title>Acme launches support agent powered by Gemini 4</title><link>b</link>"
                "<pubDate>Wed, 10 Dec 2026 01:00:00 GMT</pubDate></item></rss>")
        (items, _, dropped), _ = self.run_feeds({"models", "products"}, body=body)
        self.assertEqual([i["topic"] for i in items], ["products"])
        self.assertEqual([d["title"] for d in dropped], ["How Mozilla used GPT-6 Cyber to harden Firefox"])

    def test_dropped_titles_are_kept_for_audit(self):
        (_, _, dropped), _ = self.run_feeds({"models", "products"})
        self.assertEqual([d["title"] for d in dropped], ["Our 2026 sustainability report"])

    def test_require_ai_drops_non_ai(self):
        feed = {"id": "f", "url": "u", "vendor": "V", "topics": ["products"], "require_ai": True}
        body = "<rss><item><title>新店開幕推出優惠</title><link>l</link><pubDate>Wed, 10 Dec 2026 01:00:00 GMT</pubDate></item></rss>"
        (items, _, dropped), _ = self.run_feeds({"products"}, body=body, feed=feed)
        self.assertEqual((items, len(dropped)), ([], 1))

    def test_ai_term_needs_word_boundary(self):
        self.assertIsNone(news.term_re(CFG["ai_terms"]).search("the main said"))

    def test_product_verb_stems_match_inflections(self):
        rx = news.term_re(CFG["product_verbs"], inflect=True)
        for t in ["Introducing Gemini Live", "OpenAI launches Atlas", "Meta announced Muse", "Rolling out today"]:
            self.assertIsNotNone(rx.search(t), t)

    def test_ai_term_next_to_cjk(self):
        self.assertIsNotNone(news.term_re(CFG["ai_terms"]).search("推出開放權重AI模型"))

    def test_non_breaking_hyphen_in_model_name(self):
        body = ("<rss><item><title>Introducing GPT\u20116.3 Astra</title><link>a</link>"
                "<pubDate>Wed, 10 Dec 2026 01:00:00 GMT</pubDate></item></rss>")
        (items, _, _), _ = self.run_feeds({"models", "products"}, body=body)
        self.assertEqual([i["topic"] for i in items], ["models"])


class SkillsTest(unittest.TestCase):
    def run_skills(self, results, state):
        return news.fetch_skills(CFG, state, NOW, fetch=lambda u: json.dumps({"items": results}), pause=0)

    def test_surge_from_snapshot_and_new_repo(self):
        state = {"github": {"stars": {"a/old": {"stars": 1000, "date": "2026-12-09"}}}}
        results = [repo("a/old", 1400), repo("b/new", 500, created="2026-12-08T00:00:00Z"),
                   repo("c/quiet", 50000)]
        skills, health = self.run_skills(results, state)
        self.assertEqual([(s["id"], s["reason"], s["delta_per_day"]) for s in skills],
                         [("a/old", "surge", 400), ("b/new", "new", None)])
        self.assertEqual(state["github"]["stars"]["c/quiet"]["stars"], 50000)
        self.assertEqual(health["status"], "baseline")

    def test_signals(self):
        sig, prelim, _ = news.signals(repo("x/y", 1, archived=True, license=None), NOW.date(), CFG["github"])
        self.assertEqual(prelim, "不建議")
        self.assertIn("沒有可辨識的 license", sig)

    def test_all_queries_fail(self):
        def boom(u):
            raise OSError("down")
        skills, health = news.fetch_skills(CFG, {}, NOW, fetch=boom, pause=0)
        self.assertEqual((skills, health["status"]), ([], "unreachable"))

    def test_readme_flags(self):
        s = [{"id": "a/b", "archived": False, "readme": None, "readme_flags": []}]
        with tempfile.TemporaryDirectory() as d:
            old = news.ROOT
            news.ROOT = Path(d)
            try:
                news.attach_readmes(s, Path(d) / "r", fetch=lambda u: "Adds a SessionStart hook to ~/.claude")
            finally:
                news.ROOT = old
        self.assertEqual(s[0]["readme_flags"], ["hook", "寫入 home 設定"])


class SubsTest(unittest.TestCase):
    def test_default_and_db(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "subs.json"
            subs, src = news.load_subs(CFG, p)
            self.assertEqual((src, subs["skills"]), ("default", True))
            p.write_text('{"skills": false}')
            subs, src = news.load_subs(CFG, p)
            self.assertEqual((src, subs["skills"], subs["models"]), ("db", False, True))


if __name__ == "__main__":
    unittest.main()
