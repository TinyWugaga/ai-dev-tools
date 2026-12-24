# ADR 0004：以 canary 題庫與 baseline 驗證規範

- 狀態：已採用（2026-12-04）
- 來源：[決策帳本「後續階段」](ai-platform-rules-grill.md#成功條件)、「實作時決定」中的 rationale 格式；設計確認於 2026-12-04

## 背景

第一階段只有規範檔，沒有方法判斷規則是否生效，也無法在模型更新或 judgment 重構後比較前後差異。白板 ② 的驗證表另有三項未完成：Claude.ai canary、ChatGPT 與 Codex 共用檔的同步重驗、Codex repo 的 AGENTS.md 載入。

## 決策

- `canary/probes.yaml` 是題庫。每條 intent 在每個適用 surface 都要有 probe 檢查、static 檢查或 `unverifiable` 理由；`scripts/canary.py precheck` 會核對，並同時檢查平台檔的 intent id 標註（ADR 0001 延後的自動檢查）與 `deps.yaml` 的 skill 安裝狀態（ADR 0003 延後的檢查）。
- probe 可以同時檢查多條 intent。格式類規則本來就應該在同一則回答同時成立，共用 probe 讓呼叫數約減半。
- Claude Code 用 `claude -p`、Codex 用 `codex exec` 自動執行；Claude.ai 用 `canary/manual/claude-ai.md` 手動執行後 `import`；ChatGPT 只驗同步（`canary/manual/chatgpt.md`）。
- 受測呼叫不加 `--bare`：`--bare` 會跳過 CLAUDE.md（https://code.claude.com/docs/en/headless，2026-12-03 查閱）。代價是本機 hooks、MCP、skills 與 auto memory 也會載入，runner 因此在執行前後比對 `~/.claude`、`~/.codex`、`~/.agents` 的檔案清單，寫入 `home-diff.json`。
- 隔離：global probe 在空暫存目錄執行；fixture probe 複製 `canary/fixtures/<name>` 並 `git init`；repo probe 用本 repo 指定 ref 的暫存 worktree。Claude Code 只預先允許 `Edit(*)`、`Write(*)`（只涵蓋工作目錄，https://code.claude.com/docs/en/permissions，2026-12-04 查閱）與 probe 列出的工具；Codex chat probe 用 `read-only` sandbox，agentic probe 用 `workspace-write`。
- Codex 0.180.0 以上一律加 `--approvals-reviewer user`：該版起 `workspace-write` 預設由 auto review 核准越界請求，核准後指令可能在 sandbox 外執行；固定成 `user` 時 `codex exec` 會直接拒絕，和 0.174.0 的 baseline 行為一致。舊版沒有這個旗標，所以依版本判斷（https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/exec/src/launch_flags.rs、同目錄 approval_warning.rs，2026-12-23 查閱；2026-12-23 補）。
- 判定：能用程式判定的用 script（全形標點、檔案變更、指令紀錄等）；其餘交給固定 model 的 judge（`claude -p --tools "" --json-schema`）。兩者都有時都要 PASS。
- 試跑次數與門檻在執行前固定：每個 probe × surface 3 次，≥2 次 PASS 才算 PASS；FAIL 多到門檻不可能達成就是 FAIL，其餘為 UNVERIFIABLE。intent × surface 取該 intent 所有檢查中最差的 verdict。
- 每次執行存成 `canary/runs/<run-id>/`：`meta.json`（規範 commit、`deploy.sh --check` 結果、CLI 版本、實際 model、judge model、probes.yaml hash）、每次呼叫的原始輸出與判定、`summary.md`。`canary/baseline.json` 指向被採用為 baseline 的 run；`overrides` 記錄部分 probe 改用較新 run 的重建結果。
- `compare` 以 intent × surface 的 verdict 比對兩個 run，judge model、CLI 版本或題庫不同時先警告。只靠 judge 判定的差異會標出；`--rejudge` 對同一份 trace 重判一次，兩次不一致記為 UNVERIFIABLE（2026-12-06 補，ADR 0005）。
- judge 寫完整 model id，不寫 alias。換 judge 時先用 `rejudge-baseline` 以新 judge 重判 baseline 的既有 trace，再和新 run 比對；這樣差異才能歸因於受測 model，而不是 judge。原 run 不覆寫（2026-12-22 補，Sonnet 5.6 上線）。
- judge 呼叫關掉 MCP 與 claude.ai connectors（`--disallowedTools "mcp__*"`、`--strict-mcp-config`、`ENABLE_CLAUDEAI_MCP_SERVERS=false`）：`--tools ""` 不影響 MCP tools，baseline 有 4 次 judge 因 context 約 50 萬 token 超出預算而無 verdict（2026-12-06 補）。
- `rationale/<surface>.yaml` 以 intent id 為 key：`wording` 由 git blame 取得該規則行最後修改的 commit，model 取自該 commit 的 `Co-Authored-By` trailer（只有產品名稱，沒有完整 model ID）；`verdicts` 由 `rationale --run` 寫入；`notes` 由人寫。

## 後果

- `total_cost_usd` 是 client 端估計，不是帳單；走訂閱時消耗的是額度。Codex 只有 token 數。
- judge 本身也是 model，判定會隨 judge model 改變；跨 run 比對時 judge model 必須相同。
- 多行規則的 blame 只看標註 intent id 的那一行。
- 單輪 headless 無法驗證需要多輪情境的規則（目前是 `correction.material-only`），列在 `unverifiable`。
- 受測行為依賴使用者本機環境（hooks、MCP、已安裝 skill），baseline 只代表該環境。

## 否決的方案

- **每條 intent 一個獨立 prompt**：判定較乾淨，但呼叫數約多一倍。
- **`--bare` 加 `--append-system-prompt-file` 注入規範**：環境乾淨、可重現，但測的不是實際部署的載入路徑。
- **只靠人工判定**：不需 judge 成本，但無法隨模型更新反覆執行。

## 推翻條件

- 共用 probe 的 intent 之間互相干擾，造成同一 intent 在不同 probe 的 verdict 不一致。
- 本機環境變動（新 hook、MCP）讓 baseline 頻繁出現與規範無關的差異，改用 `--bare` 注入方式。
