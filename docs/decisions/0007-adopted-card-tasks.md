# ADR 0007：採納的建議卡轉成待辦，使用者逐件接受後由 AI 開 draft PR

- 狀態：已採用（2026-12-20）。第一階段 PR 47／48；第二階段 S5 通過（2026-12-20）；第三階段排程 prompt 見 `dashboard/RUNNER.md`
- 來源：設計文件 https://claude.ai/artifact/QUZZv2wpd4JmzjRpgptHxv ；修訂 `dashboard/docs/decisions/ai-update-dashboard-grill.md` 的非目標「不自動開 PR」與硬約束「dashboard 只建議」

## 背景

dashboard 的「採納」只寫 `dispositions/<key>`，之後沒有任何後續動作，也沒有「已完成」狀態；規範改不改全靠使用者自己記得。使用者要求新增「待辦任務」區：採納後自動建待辦，確認接受後交給 AI 執行。

## 決策

- 採納的卡自動在 Artifact db 建 `tasks/<key>`（`state: draft`），存卡片快照；頁面載入時替已採納但沒有待辦的卡補建。卡片改回未處理時，只刪除仍是 `draft` 的待辦。
- 狀態：`draft` →（使用者接受）`accepted` →（執行排程認領）`running` → `pr_open` → `done`；分支 `rejected`（使用者退回或 PR 被關閉）、`failed`（可重新接受）。
- 頁面只寫 `draft`、`accepted`、`rejected` 與補充指示 `note`；其餘狀態由執行排程回寫。
- 待辦要建立在另一筆待辦還沒 merge 的 PR 上時，執行排程不動手，只寫 `waits_on_pr`（PR 編號），頁面顯示「等待 PR <n> 完成」；該 PR merge 或關閉後由排程清空，再照常處理（2026-12-21 Tiny 要求）。
- 使用者在頁面按「接受」，只核准開 draft PR。merge、`scripts/deploy.sh`、付費 canary 仍須使用者另外處理或在 thread 打字核准。
- 每日偵測排程（Mac 本機）維持唯讀、不開 PR；開 PR 的只有另一個雲端執行排程，且只處理 `accepted` 的待辦。

## 分階段

1. 頁面「待辦任務」區與 `tasks` collection（本 ADR 生效範圍）。
2. 一次性 spike S5：雲端排程能否讀 `tasks`、回寫狀態、開 draft PR。（2026-12-20 通過：新 session 排程有 db 工具，`db_get`／`db_write` 帶 `ifVersion` 正常，push 與 draft PR 成功；auto mode 第一次會擋 `git push`，原樣重送即過；PR 作者是使用者本人，不能 request review。）
3. 正式執行排程與 PR 狀態同步。

## 後果

- 建議卡的 `suggested_change` 由排程讀外部 changelog 後產生，會間接流進有寫入權限的 agent。緩解：逐件人工接受、執行者把待辦欄位當資料、只開 draft PR、不自動 merge。
- 第二、三階段完成前，`accepted` 的待辦不會有人處理；頁面要讓使用者看得出來「等排程」。

## 推翻條件

- S5 證實雲端排程無法寫 db 或開 PR：待辦區保留為人工清單，不做自動執行。
- 執行排程開出的 PR 多數被關閉：改回只產生待辦、不自動開 PR。
