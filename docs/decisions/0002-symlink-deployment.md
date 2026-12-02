# ADR 0002：全域規範檔以 symlink 部署

- 狀態：已採用（2026-12-02）；Codex 端待 spike S1 確認
- 來源：[決策帳本 #2](ai-platform-rules-grill.md#2-部署方式--需-adr)

## 背景

全域規範檔要放在各平台讀取的位置：`~/.claude/CLAUDE.md`、`~/.codex/AGENTS.md`，Claude.ai 則是網頁上的 preferences 欄位。舊版靠複製部署，repo 與 home 端常常不一致。

另有兩個約束：

- agent 不直接寫入 `~/.claude`、`~/.codex`、`~/.agents`（repo 規則 `repo.no-home-writes`），home 端的變更由使用者執行。
- ChatGPT 與 `~/.codex/AGENTS.md` 雙向同步。這是使用者 2026-10-09 實測的結果，沒有官方來源。

## 決策

- `~/.claude/CLAUDE.md` → `surfaces/claude-code/CLAUDE.md`、`~/.codex/AGENTS.md` → `surfaces/codex/AGENTS.md`，都用 symlink。
- 由 `scripts/link.sh` 建立，使用者自行執行：
  - 不帶參數：既有檔案先改名為 `*.bak-<timestamp>`，再建立 symlink，最後執行檢查。
  - `--check`：逐一回報 `ok`／`DRIFT`／`MISSING`，有異常時 exit 1。
  - `--claude-ai`：輸出去掉 intent 註解的 `surfaces/claude-ai/preferences.md`，由使用者手動貼到 Claude.ai。

帳本原本寫「不需要 script」。實作時仍加了 `link.sh`，原因是備份與 drift 檢查都要可重複執行；`link.sh` 只建 symlink，不複製內容，所以 drift 的來源仍然只有「symlink 被換掉」這一種。

## 後果

- repo 檔就是部署檔，改完 commit 即生效，不需要重新部署。
- 切換 branch 會同時改變全域規範。在實驗 branch 上改規則，會直接影響其他專案的 session。
- Claude.ai 端仍是手動複製，會 drift；只能靠修改 preferences 後重新貼上。Claude.ai preferences 的字數上限目前不明。
- 若 repo 搬移位置，symlink 會失效；`--check` 會回報 `DRIFT` 或 `MISSING`。

## 否決的方案

- **copy script 加 drift 檢查**：第一階段時間不夠，保留為 S1 失敗時的退路。
- **手動複製**：同步問題不變。

## 推翻條件

- spike S1：在 ChatGPT 改一次 instructions 後執行 `ls -la ~/.codex/AGENTS.md`。
  - 仍是 symlink → 維持本決策。
  - 變成一般檔案 → Codex 端改用 copy script 加 drift 檢查，Claude Code 端維持 symlink。
