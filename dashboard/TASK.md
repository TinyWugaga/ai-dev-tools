# 每日任務 prompt（4c 建排程時使用，尚未排程）

在 `dashboard/` 資料夾建立 Claude 桌面 app 的本機 scheduled task，權限模式 Auto，套用 `dashboard/.claude/settings.json`（決策 S3b）。

```text
1. 執行 python3 scripts/fetch.py。輸出 skip 就結束。
2. 讀 data/reports/<今天>.md。對「命中關鍵字的新項目」逐項判斷是否影響規範、canary runner 或 model 設定。
3. 需要時用 python3 scripts/evidence.py [--home] <詞> 取得 檔案:行號 與 intent id。
4. 依決策 #4 的欄位寫 data/reports/<今天>-cards.md：兩邊證據缺一邊就降為「觀察」；
   新 model 一定產出報告卡；排序 breaking → 新 model → recommended → 其他。
5. 不修改 ~/.claude、~/.codex、surfaces/ 或任何規範檔；不 commit、不 push、不開 PR。
```
