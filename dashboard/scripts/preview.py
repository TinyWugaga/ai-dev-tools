#!/usr/bin/env python3
"""本機預覽 dashboard：提供 site/ 的檔案，/data.json 指向 data/site/data.json。

改 site/theme.css 或 site/index.html 後重新整理瀏覽器即可。db（處置狀態）只在 claude.ai 上有，本機按鈕會停用。
"""
import argparse
import functools
import http.server
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
DATA = ROOT / "data" / "site" / "data.json"


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?")[0] == "/data.json":
            body = DATA.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--port", type=int, default=8000)
    ap.add_argument("--rebuild", action="store_true", help="先重跑 build_data.py")
    args = ap.parse_args()
    if args.rebuild or not DATA.exists():
        subprocess.run([sys.executable, str(ROOT / "scripts" / "build_data.py")], check=False)
    if not DATA.exists():
        print("error   找不到 %s，先確認 data/reports/ 有報告" % DATA)
        return 1
    handler = functools.partial(Handler, directory=str(SITE))
    with http.server.ThreadingHTTPServer(("127.0.0.1", args.port), handler) as srv:
        print("serving http://localhost:%d （Ctrl+C 結束）" % args.port)
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
