# ai-update-dashboard

階段 4 的偵測層：每天抓 A 層官方來源、和前一次比對，產出附雙邊證據的建議卡。規範的修改仍由使用者在 ai-dev-tools 開 PR（ADR 0005）。

設計見 [docs/decisions/ai-update-dashboard-grill.md](docs/decisions/ai-update-dashboard-grill.md)（2026-12-06 從 `~/Desktop/Apps/ai-update-dashboard` 搬入，內容未改）。

| 路徑 | 用途 |
| --- | --- |
| `sources.json` | A 層來源與相關關鍵字 |
| `scripts/fetch.py` | 抓取、diff，寫 `data/items.jsonl`、`data/state.json`、`data/reports/<日期>.md`；同一天只跑一次（`--force` 重跑） |
| `scripts/evidence.py` | 建議卡的 `evidence_current`：規範檔的 `檔案:行號` 與 intent id；`--home` 另外唯讀搜部署檔 |
| `TASK.md` | 每日排程的 prompt（4c） |
| `.claude/settings.json` | 唯讀限制：deny 寫入 `~/.claude` 並啟用 sandbox（S3b） |
| `spikes/` | S2 的測試頁面原始碼 |

只用 Python 標準函式庫：`python3 dashboard/scripts/fetch.py`。
