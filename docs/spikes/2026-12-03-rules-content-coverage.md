# 白板「規範內容」做法落檔核對

- 日期：2026-12-03
- 來源：白板「AI 平台使用規範」第 2 頁「AI 平台規範內容」的「建議延伸：對應每個目標的做法」。
- 對照對象：`surfaces/claude-code/CLAUDE.md`（CC）、`surfaces/codex/AGENTS.md`（Codex）、`surfaces/claude-ai/preferences.md`（Claude.ai）、本 repo 的 `CLAUDE.md`／`AGENTS.md`，以及 tiny-agents-skills `main` 上的 `judgment`、`dispatch`。
- 判定：✅ 已寫進平台檔；🟡 只在 skill 或部分平台；❌ 未落檔。

| # | 做法 | 判定 | 現況 |
|---|------|------|------|
| 1 | intent 標 id，用 id 比對漏同步 | ✅ | `repo.intent-id-sync`（本 repo `CLAUDE.md`、`AGENTS.md`）；所有平台檔規則行尾已標 id。比對是人工，自動檢查屬階段 2 |
| 2 | 交接固定格式：目標、已定決策、證據、未完成 | ❌ | `trigger.handoff` 只規定何時給 handoff，沒有規定欄位。dispatch 派工模板有「目標」但不是交接格式 |
| 3 | 交互查核：附證據、作者決定採納、同一點來回 2 輪交使用者裁決 | 🟡 | 平台檔沒有對應 intent。`judgment` 的 `bounded-review.md` 涵蓋多 reviewer、證據與 Owner 裁決，但只在 judgment 被觸發且走 full review 時載入；Claude.ai 與 ChatGPT 端沒有 |
| 4 | 先搜尋再讀，限定讀取範圍 | ❌ | 平台檔沒有。`workflow.staged-plan` 只把「未指明範圍的大量讀取」當大型任務的判準；dispatch 只在派工時談範圍 |
| 5 | 總結設長度上限，細節落檔 | 🟡 | `output.long-to-file` 三平台都有「細節落檔」；長度上限只有 CC 寫了（超過 50 行落檔），Codex、Claude.ai 沒有門檻，也沒有「總結」本身的上限 |
| 6 | 同一錯誤失敗 2 輪就停 | ✅ | `retry.stop-after-two`（CC、Codex）；Claude.ai 是 chat，該 intent 只適用 agentic |
| 7 | 動手前先寫驗收條件 | ❌ | 平台檔沒有。`judgment` 只在完成判斷時核對驗收條件，不要求動手前寫 |
| 8 | 測試要先看到失敗 | ❌ | 平台檔與 `judgment` 都沒有 |
| 9 | 用全新 context 對照需求複核 | 🟡 | `judgment` 有「Fresh-context 驗收」（文件與規則變更必做）；平台檔只在 CC 的 `trigger.skill-absent-fallback`（judgment 缺席時）提到。Codex、Claude.ai 平台檔沒有 |
| — | ai-dev-models 表 | 不在本次範圍 | 階段 3 |

## 補上時要先決定的事

- ❌ 與 🟡 項目要新增 intent 還是改既有 intent（例如 #5 擴充 `output.long-to-file`、#2 擴充 `trigger.handoff`）。
- 放平台檔還是放 skill：#3、#9 已在 `judgment`，補進平台檔會變成重複；#7、#8 若放 `judgment` 要到 tiny-agents-skills 改。
- Claude.ai（chat）適用哪些：#4、#8 對 chat 意義不大。

## 處理結果（2026-12-04）

使用者採用以下分流：
- 平台檔：#2 擴充 `trigger.handoff`（三平台）、#4 新增 `read.search-first`（agentic）、#7 新增 `workflow.acceptance-first`（agentic）、#5 把 50 行落檔門檻同步到 Codex 與 Claude.ai（不另設總結字數上限）。
- #8 測試先看到失敗：原定放 judgment，但 judgment `SKILL.md` 是 Batch 23b 綁定的受測版本（bundle `93956caa…`，暫停中），改動會改變 identity。先以 `verify.test-fails-first` 寫進 Claude Code 與 Codex 平台檔；Batch 23b 收尾後再評估移入 judgment。2026-12-05 已移入 judgment（tiny-agents-skills PR #4、#5），平台檔移除 `verify.test-fails-first`，Claude Code 的 judgment 缺席替代做法補上這一項，canary P20 改掛 `trigger.judgment`。
- 不改：#3、#9 已由 judgment 的 bounded-review 與 Fresh-context 驗收涵蓋，不在平台檔重複。
