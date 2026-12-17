#!/usr/bin/env python3
import http.client
import io
import sys
import unittest
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch  # noqa: E402


class FakeOpener:
    def __init__(self, outcomes):
        self.outcomes = list(outcomes)
        self.calls = 0

    def __call__(self, req, timeout):
        self.calls += 1
        o = self.outcomes.pop(0)
        if isinstance(o, Exception):
            raise o
        return io.BytesIO(o)


def run(outcomes, **kw):
    opener, slept = FakeOpener(outcomes), []
    try:
        return fetch.get("https://example.com/x", delays=(5, 15, 30), sleep=slept.append, opener=opener, **kw), opener, slept
    except Exception as e:
        return e, opener, slept


class GetTest(unittest.TestCase):
    def test_recovers_after_transient_errors(self):
        body, opener, slept = run([http.client.IncompleteRead(b""), ConnectionResetError(), b"ok"])
        self.assertEqual(body, "ok")
        self.assertEqual(slept, [5, 15])

    def test_gives_up_with_diagnostics(self):
        err, opener, slept = run([http.client.IncompleteRead(b"ab")] * 4)
        self.assertIsInstance(err, fetch.FetchError)
        self.assertEqual(opener.calls, 4)
        self.assertEqual(slept, [5, 15, 30])
        self.assertIn("IncompleteRead after 4 attempts (2 bytes", str(err))
        self.assertIn("proxy=", str(err))

    def test_allow_partial_returns_last_partial(self):
        body, _, _ = run([http.client.IncompleteRead(b"<rss>")] * 4, allow_partial=True)
        self.assertEqual(body, "<rss>")

    def test_http_error_not_retried(self):
        e404 = urllib.error.HTTPError("https://example.com/x", 404, "Not Found", {}, None)
        err, opener, slept = run([e404])
        self.assertIs(err, e404)
        self.assertEqual((opener.calls, slept), (1, []))

    def test_url_error_retried(self):
        body, opener, _ = run([urllib.error.URLError(OSError("reset")), b"ok"])
        self.assertEqual((body, opener.calls), ("ok", 2))


if __name__ == "__main__":
    unittest.main()
