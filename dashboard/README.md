# ai-update-dashboard

階段 4 的偵測層：每天抓 A 層官方來源、和前一次比對，產出附雙邊證據的建議卡。規範的修改仍由使用者在 ai-dev-tools 開 PR（ADR 0005）。

設計見 [docs/decisions/ai-update-dashboard-grill.md](docs/decisions/ai-update-dashboard-grill.md)（2026-12-06 從 `~/Desktop/Apps/ai-update-dashboard` 搬入，內容未改）。

| 路徑 | 用途 |
| --- | --- |
| `sources.json` | A 層來源與相關關鍵字 |
| `scripts/fetch.py` | 抓取、diff，寫 `data/items.jsonl`、`data/state.json`、`data/reports/<日期>.md`；同一天只跑一次（`--force` 重跑） |
| `scripts/evidence.py` | 建議卡的 `evidence_current`：規範檔的 `檔案:行號` 與 intent id；`--home` 另外唯讀搜部署檔 |
| `TASK.md` | 每日排程的建立方式、prompt 與 S3b 重驗（4c） |
| `.claude/settings.json` | 唯讀限制：deny 寫入 home 端、sandbox 與來源主機白名單（S3b） |
| `spikes/` | S2 的測試頁面原始碼 |

只用 Python 標準函式庫：`python3 dashboard/scripts/fetch.py`。

- `gh_releases` 來源分頁抓取（`per_page` 預設 5、`max_pages` 預設 10），翻到已看過的正式版就停。GitHub releases API 每筆含完整 assets 清單，大頁容易在傳輸中被截斷；prerelease 洗版時也要靠翻頁才找得到正式版。
- exit code：單一來源失敗只記在報告的「來源健康度」並印 `warn` 行，仍回 0；所有來源都失敗才回 1。
