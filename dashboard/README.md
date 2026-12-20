# ai-update-dashboard

階段 4 的偵測層：每天抓 A 層官方來源、和前一次比對，產出附雙邊證據的建議卡。規範的修改走 ai-dev-tools 的 PR（ADR 0005）；採納的卡會轉成待辦，使用者接受後才由 AI 開 draft PR（ADR 0007）。

設計見 [docs/decisions/ai-update-dashboard-grill.md](docs/decisions/ai-update-dashboard-grill.md)（2026-12-06 從 `~/Desktop/Apps/ai-update-dashboard` 搬入，內容未改）。

| 路徑 | 用途 |
| --- | --- |
| `sources.json` | A 層來源與相關關鍵字 |
| `scripts/fetch.py` | 抓取、diff，寫 `data/items.jsonl`、`data/state.json`、`data/reports/<日期>.md`；同一天只跑一次（`--force` 重跑）；傳輸中斷間隔 5／15／30 秒重試，失敗時錯誤欄記嘗試次數、bytes、耗時與是否走 proxy；測試 `scripts/test_fetch.py` |
| `scripts/evidence.py` | 建議卡的 `evidence_current`：規範檔的 `檔案:行號` 與 intent id；`--home` 另外唯讀搜部署檔 |
| `scripts/build_data.py` | 彙整 `data/reports/` 的健康度表與 `<日期>-cards.json`，寫 `data/site/data.json`，並檢查卡片欄位 |
| `site/index.html` | dashboard 頁面原始碼（Artifact「AI 更新雷達」）；讀同層 `data.json`，處置狀態存 Artifact db 的 `dispositions/<key>` |
| `site/tasks.js` | 「待辦任務」分頁（進行中與已結束分成兩區）：採納的卡自動建 Artifact db 的 `tasks/<key>`，使用者接受、退回或補充指示；狀態流見 ADR 0007 |
| `site/news.js` | 「重大消息」頁：讀 `data.json` 的 `news`，訂閱開關存 Artifact db 的 `subscriptions/<topic>` |
| `site/theme.css` | 淺色與深色配色變數；本機用 `python3 dashboard/scripts/preview.py` 開 http://localhost:8000 預覽，改完重新整理 |
| `scripts/preview.py` | 本機預覽伺服器：提供 `site/`，`/data.json` 指向 `data/site/data.json`（沒有時先跑 `build_data.py`） |
| `news.json` | B 層重大消息的主題、RSS feed 與 GitHub 熱門 repo 查詢設定 |
| `scripts/news.py` | 依訂閱只抓有開的主題，寫 `data/news/<日期>.json`；star 快照與 feed 已看過的連結存 `data/news_state.json`；測試 `scripts/test_news.py` |
| `RUNNER.md` | 待辦執行排程（雲端，每天 12:00）的設定與 prompt：處理 `accepted` 的待辦、開 draft PR、同步 PR 狀態（ADR 0007） |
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

## 重大消息（B 層）

決策 #2 的 B 層、#3 的訂閱主題：只供閱讀，不產生建議卡，也不寫進 `days`。和決策原文的差別是第一階段不用 LLM 搜尋，改由 `news.py` 抓官方 RSS 與 GitHub search API，結果可重現、可去重。

- 主題（受控詞彙）：`models` 他廠新模型、`products` AI 產品與服務動態、`skills` 熱門 skill／plugin。同一則消息先歸 `models`，其餘有產品動作的歸 `products`；提到台灣的排前面。
- 訂閱：頁面寫 db `subscriptions/<topic>` = `{topic, enabled, at}`，每日任務讀出後寫 `data/subscriptions.json`。沒訂閱的主題不發任何 request；檔案不存在時用 `news.json` 的 `default`。
- 熱門 repo：每天存 star 快照，增量 ≥ `min_daily_delta`／日算暴增；近 `new_repo_days` 天建立且 star ≥ `min_new_repo_stars` 算新竄起。第一次執行沒有快照，只會有新 repo。
- 沒對到主題規則的消息不丟棄紀錄：標題寫進 `dropped_items`（最多 80 則），頁面「已濾掉」清單用來檢查漏判。
- 收藏：每則消息與熱門 repo 右側的 ☆ 寫 db `favorites/<key>`（存當下快照：標題、譯文、網址、摘要、來源資訊、`saved_at`），工具列「★ 收藏」開關收藏面板。快照讓消息離開 14 天視窗後仍可查看。
- 新增 feed 要同步把主機加進 `.claude/settings.json` 的 `sandbox.network.allowedDomains`。
- `data.json` 的 `news` 是頂層欄位，`days` 與 `schema_version` 不變。

### verdicts.json

每日任務對 `skills` 中有 `readme` 的項目判讀，寫 `data/news/<日期>-verdicts.json`：

```json
{"schema_version": 1, "date": "2026-12-10",
 "verdicts": [{"id": "owner/repo", "verdict": "可以試 | 先觀察 | 不建議",
               "reasons": ["指出 README 或 signals 的依據"], "overlaps": "重疊的現有 skill 或 null"}]}
```

每日任務另寫 `data/news/<日期>-zh.json`，放英文標題、摘要、repo 描述的繁中翻譯（key 是 item 的 `id` 與 repo 的 `owner/repo`）；頁面顯示譯文，滑鼠停留顯示原文。

`build_data.py` 遇到 verdict 不在三個值內、id 不在當天清單、或缺 reasons 就印 `warn`。
