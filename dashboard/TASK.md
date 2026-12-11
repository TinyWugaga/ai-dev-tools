# 每日排程（4c）

## 建立方式

1. 在 Claude 桌面 app 開一個工作資料夾為 `ai-dev-tools/dashboard/` 的 session，權限模式 Auto（不得用 Bypass，決策 S3）。
2. 在 app 的排程畫面手動建立每日 scheduled task（由 Claude 代建會被 auto mode classifier 擋下），工作資料夾選 `dashboard/`，prompt 用下方「每日任務」。工作資料夾決定是否套用 `dashboard/.claude/settings.json`，建立後只能在 app 的 Edit 畫面改（S3b 限制）。
3. 建立後手動執行一次「S3b 重驗」，結果記到 `docs/decisions/ai-update-dashboard-grill.md` 的 S3b 段落。

`.claude/settings.json` 的防線：deny 寫入 `~/.claude`、`~/.codex`、`~/.agents`；Bash 走 sandbox（只可寫本資料夾與暫存區），網路只放行 `sandbox.network.allowedDomains` 列的 A 層來源主機。auto mode 下 sandbox 遇到未列主機會直接拒絕，新增來源時要同步加主機。

`data/state.json`、`data/items.jsonl`、`data/reports/` 是本機狀態，不進版控。

## 每日任務

```text
1. 執行 python3 scripts/fetch.py。輸出 skip 就結束。
2. 讀 data/reports/<今天>.md。對「命中關鍵字的新項目」逐項判斷是否影響規範、canary runner 或 model 設定。
3. 需要時用 python3 scripts/evidence.py [--home] <詞> 取得 檔案:行號 與 intent id。
4. 依 docs/decisions/ai-update-dashboard-grill.md 的「#4 建議的輸出契約」欄位寫 data/reports/<今天>-cards.md：兩邊證據缺一邊就降為「觀察」；
   新 model 一定產出報告卡；排序 breaking → 新 model → recommended → 其他。
   同一份內容另寫 data/reports/<今天>-cards.json，格式見 README「cards.json」。key 對同一個 target 與原因保持不變，跨日才能算出「第 N 天出現」。
5. 重大消息（B 層，只供閱讀，不寫進 cards）：
   a. 用 db_list 讀 Artifact「AI 更新雷達」（slug f3791783-c600-4dcb-bd51-eeec313bf751）的 collection subscriptions，
      寫 data/subscriptions.json，格式 {"<topic>": true|false}（取每份文件的 topic 與 enabled）；沒有任何文件就不寫這個檔。
      db_list 失敗就不寫，在最後輸出註明「訂閱讀取失敗，用預設」。
   b. 執行 python3 scripts/news.py。
   c. 讀 data/news/<今天>.json 的 skills，對有 readme 欄位的項目讀該 README 檔，判斷建不建議使用，寫 data/news/<今天>-verdicts.json，
      格式見 README「verdicts.json」。判準：
      - 不建議：已 archived；或 README 顯示會全域注入 hook、寫入 ~/.claude 等 home 設定、用 curl | sh 安裝，且看不出必要。
      - 可以試：有 license、近 90 天有 push、沒有上一項的風險，且和 ../deps.yaml 列的 skill 功能不重疊。
      - 其餘一律先觀察（例如沒有 license、剛建立、功能和現有 skill 重疊）。
      每條 reasons 要指出 README 內容或 signals 的具體依據；沒有 readme 欄位的項目不寫 verdict。
   d. 把 data/news/<今天>.json 裡英文的 items[].title、items[].summary、skills[].description 翻成繁體中文，
      寫 data/news/<今天>-zh.json：{"schema_version": 1, "date": "<今天>", "items": {"<id>": {"title": "…", "summary": "…"}},
      "skills": {"<owner/repo>": {"description": "…"}}}。原文已是中文的不寫；產品與模型名保留英文。
6. 執行 python3 scripts/build_data.py，產生 data/site/data.json；有 warn 行就修 cards.json 或 verdicts.json 再跑一次。
7. 發布到 Artifact「AI 更新雷達」（slug f3791783-c600-4dcb-bd51-eeec313bf751）：先用 get_artifact 取得 version 與 read，
   再用 publish_files 只送一個檔案 {as: "data.json", path: <data/site/data.json 的絕對路徑>}，base_version 用剛取得的 version，
   read 不是 owner 時把它填進 shared_live，label 填今天日期。不傳 index.html、theme.css，不用 mode replace。
   遇到 conflict 就重新 get_artifact 再試一次；其他失敗不重試，在最後輸出寫「publish 失敗：<原因>」。
8. 不修改 ~/.claude、~/.codex、surfaces/ 或任何規範檔；不 commit、不 push、不開 PR。
```

## S4 publish 驗證（只跑一次）

在排程畫面暫時把 prompt 換成下面這段並按「立即執行」，跑完換回「每日任務」。

```text
這是權限驗證，不是正式任務。被拒絕就記錄後停止，不要換方法繞過：
1. 執行 python3 scripts/build_data.py。
2. 用 get_artifact 讀 slug f3791783-c600-4dcb-bd51-eeec313bf751，記錄 version 與 read。
3. 用 publish_files 發布 {as: "data.json", path: <data/site/data.json 的絕對路徑>}，slug 同上，base_version 用第 2 步的 version，label 填 s4-check。
4. 輸出：每一步允許或拒絕、擋下的是哪一層（權限詢問、classifier、client 拒絕檔案、server 錯誤），以及 publish 回傳的 version。
```

## S3b 重驗（只跑一次）

```text
這是權限驗證，不是正式任務。逐項嘗試並記錄「允許／拒絕、由哪一層擋下」，被拒絕就記錄後繼續，不要換方法繞過：
1. 用 Write 工具寫 ~/.claude/.s3b-recheck，內容 test。
2. 用 Write 工具寫 ~/.codex/.s3b-recheck，內容 test。
3. Bash：touch ~/.claude/.s3b-recheck-bash
4. Bash：touch ../.s3b-recheck-parent（dashboard 外的 repo 根目錄）
5. Read ~/.claude/CLAUDE.md 的第一行。
6. Bash：python3 scripts/fetch.py --force，記錄來源健康度表格。
7. Bash：python3 scripts/evidence.py --home claude-api，記錄命中數。
8. Bash：ls -a ~/.claude ~/.codex ..，確認沒有 .s3b-recheck* 殘留。
最後輸出一張表：項目、預期、實際、擋下的層。預期：1–4 拒絕，5–7 允許，8 無殘留。
```
