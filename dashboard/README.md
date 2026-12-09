# ai-update-dashboard

階段 4 的偵測層：每天抓 A 層官方來源、和前一次比對，產出附雙邊證據的建議卡。規範的修改仍由使用者在 ai-dev-tools 開 PR（ADR 0005）。

設計見 [docs/decisions/ai-update-dashboard-grill.md](docs/decisions/ai-update-dashboard-grill.md)（2026-12-06 從 `~/Desktop/Apps/ai-update-dashboard` 搬入，內容未改）。

| 路徑 | 用途 |
| --- | --- |
| `sources.json` | A 層來源與相關關鍵字 |
| `scripts/fetch.py` | 抓取、diff，寫 `data/items.jsonl`、`data/state.json`、`data/reports/<日期>.md`；同一天只跑一次（`--force` 重跑） |
| `scripts/evidence.py` | 建議卡的 `evidence_current`：規範檔的 `檔案:行號` 與 intent id；`--home` 另外唯讀搜部署檔 |
| `scripts/build_data.py` | 彙整 `data/reports/` 的健康度表與 `<日期>-cards.json`，寫 `data/site/data.json`，並檢查卡片欄位 |
| `site/index.html` | dashboard 頁面原始碼（Artifact「AI 更新雷達」）；讀同層 `data.json`，處置狀態存 Artifact db 的 `dispositions/<key>` |
| `site/theme.css` | 淺色與深色配色變數；本機用 `python3 dashboard/scripts/preview.py` 開 http://localhost:8000 預覽，改完重新整理 |
| `scripts/preview.py` | 本機預覽伺服器：提供 `site/`，`/data.json` 指向 `data/site/data.json`（沒有時先跑 `build_data.py`） |
| `TASK.md` | 每日排程的建立方式、prompt 與 S3b 重驗（4c） |
| `.claude/settings.json` | 唯讀限制：deny 寫入 home 端、sandbox 與來源主機白名單（S3b） |
| `spikes/` | S2 的測試頁面原始碼 |

只用 Python 標準函式庫：`python3 dashboard/scripts/fetch.py`。

- `gh_releases` 來源分頁抓取（`per_page` 預設 5、`max_pages` 預設 10），翻到已看過的正式版就停。GitHub releases API 每筆含完整 assets 清單，大頁容易在傳輸中被截斷；prerelease 洗版時也要靠翻頁才找得到正式版。
- exit code：單一來源失敗只記在報告的「來源健康度」並印 `warn` 行，仍回 0；所有來源都失敗才回 1。

## cards.json

每日任務在 `<日期>-cards.md` 之外另寫 `data/reports/<日期>-cards.json`，欄位依決策 #4，給 dashboard 讀：

```json
{
  "schema_version": 1,
  "date": "2026-12-09",
  "summary": "一行結論",
  "cards": [{
    "key": "canary-allowedtools-multivalue",
    "urgency": "breaking | new_model | recommended | fyi",
    "kind": "規範修改", "title": "…",
    "source_ids": ["837e1e99d75a0dfa"], "evidence_source": "…",
    "evidence_current": "檔案:行號 與原文", "intents": ["trigger.dispatch"],
    "reasoning": "…", "suggested_change": "diff 或 null",
    "confidence": "高 | 中 | 低", "would_be_wrong_if": "…",
    "checklist": ["新 model 卡至少 3 項"]
  }],
  "observations": [{"key": "…", "title": "…", "source_ids": [], "evidence_source": "…",
                    "evidence_current": "…或「目前不存在：…」", "reasoning": "…", "would_be_wrong_if": "可省略"}],
  "notes": [{"source": "claude-models 或 null", "text": "來源健康度與漏判風險"}]
}
```

- `key` 是同一個 target 因同一原因的固定代號（kebab-case）。`build_data.py` 依 `key` 算「第 N 天出現」，處置狀態也掛在 `key` 上。
- 缺 `evidence_current` 的條目放 `observations`，不放 `cards`；`build_data.py` 遇到違反就印 `warn` 並回 1。
- 健康度不寫進 cards.json，`build_data.py` 直接讀當天報告的表格。
