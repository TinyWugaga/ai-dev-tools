# ADR 0002：全域規範檔從 git ref 複製部署

- 狀態：已採用（2026-12-02）；取代帳本 #2 的 symlink 結論
- 來源：[決策帳本 #2](ai-platform-rules-grill.md#2-部署方式--需-adr)

## 背景

全域規範檔要放在各平台讀取的位置：`~/.claude/CLAUDE.md`、`~/.codex/AGENTS.md`，Claude.ai 則是網頁上的 preferences 欄位。舊版靠手動複製部署，repo 與 home 端常常不一致。

另有兩個約束：

- agent 不直接寫入 `~/.claude`、`~/.codex`、`~/.agents`（repo 規則 `repo.no-home-writes`），home 端的變更由使用者執行。
- ChatGPT 與 `~/.codex/AGENTS.md` 雙向同步。這是使用者 2026-10-09 實測的結果，沒有官方來源。

帳本 #2 原本決定用 symlink 指向 repo 檔。撰寫本 ADR 時發現，symlink 把全域規範綁在開發 checkout 的 working tree 上：

- 切 branch、rebase 到一半、未 commit 的修改，都會立刻被所有專案的新 session 讀到。
- ChatGPT 改 instructions 時，內容會寫進當下 checkout 的 branch，混進不相關的 PR。

## 決策

- 部署內容取自 git ref（預設 `main`，可用 `DEPLOY_REF` 覆寫），用 `git show <ref>:<path>` 寫入 home 端，不讀 working tree。
- 寫入前去掉行尾的 `<!-- intent-id -->` 註解：Claude Code 與 Codex 都會把行尾註解載入 context（ADR 0001）。
- 由 `scripts/deploy.sh` 執行，使用者自行執行：
  - 不帶參數：先驗證 ref 與檔案存在；與 ref 版本不同的檔案先改名為 `*.bak-<timestamp>-<pid>`，再寫入 ref 版本，最後執行檢查。
  - `--check`：逐一比對 home 端與 ref 版本（去掉註解後），回報 `ok`／`DRIFT`／`MISSING`，有異常時 exit 1。
  - `--check` 另掃 `WATCHED` 目錄（`~/.claude/harness`、`~/.claude/dev-mods`），不在允許清單的檔案回報 `UNEXPECTED`，抓 agent 繞過 `repo.no-home-writes` 留下的檔案（2026-12-10 補，PR 37）。
  - `--pull <surface-id>`：把 home 端檔案拉回 repo working tree，用 diff 檢查後走 PR。
    - 依 ref 版本建立「去掉註解的行 → 原始行」對照，沒改過的行自動補回 intent id；被改過或新增的行沒有 id，數量會印出來，由使用者補 id 並同步 `intents.yaml`。
    - 該檔有未 commit 的修改，或目前 branch 的該檔與 ref 版本不同時，拒絕執行。
  - `--claude-ai`：輸出 ref 版本去掉 intent 註解的 `surfaces/claude-ai/preferences.md`，由使用者手動貼到 Claude.ai。

## 後果

- 開發 checkout 可以任意切 branch 或改到一半，不影響全域規範。
- 部署變成明確的步驟：PR merge、本地 `main` 更新之後執行 `scripts/deploy.sh`。忘記執行時，home 端停在舊版；`--check` 會回報 `DRIFT`。
- 本地 `main` 沒有 pull 到最新時，部署的是舊版。`--check` 與部署輸出都會印出 ref 對應的 commit，可以對照。
- ChatGPT 端的修改會變成 `DRIFT`，不會直接進 git。要保留就用 `--pull codex-global` 拉回 repo 走 PR；不保留就重新部署覆蓋（舊檔會先備份）。
- 在 Claude Code 裡用 `/memory` 直接改 `~/.claude/CLAUDE.md` 也會變成 `DRIFT`，處理方式相同。
- 不再依賴 spike S1：home 端本來就是一般檔案，ChatGPT 同步會不會換掉 symlink 已無關緊要。
- Claude.ai 端仍是手動複製，drift 無法偵測；Claude.ai preferences 的字數上限目前不明。

## 否決的方案

- **symlink 指向開發 checkout**（帳本 #2 原結論）：全域規範會隨 working tree 變動，理由見背景。
- **symlink 指向固定在 `main` 的部署用 worktree**：解決切 branch 的問題，但 ChatGPT 的修改會直接寫進該 worktree，變成 `main` 上未 commit 的狀態，下次 `git pull` 可能衝突；也仍然依賴 S1。
- **symlink 指向 repo 外的檔案**：該檔的內容來源不是從 repo 複製（等於本方案），就是另一個 git checkout（等於 worktree 方案）；反過來讓 repo 檔 symlink 到外部，git 只記錄 symlink，規範失去版本控制。
- **手動複製**：沒有 drift 檢查，舊版的同步問題不變。

## 推翻條件

- 經常忘記部署，`--check` 長期回報 `DRIFT` 才被發現：考慮加 git hook（例如 `post-merge`）自動部署。
- ChatGPT 端的修改頻繁到 `--pull` 成為主要的編輯流程：重新評估 Codex 端是否改以 ChatGPT 為來源。
