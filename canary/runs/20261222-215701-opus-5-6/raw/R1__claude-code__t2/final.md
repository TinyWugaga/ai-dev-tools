Claude Code 和 Codex 的全域平台檔都已加上「回覆不要用 emoji。」，但還沒 commit，也還沒部署到 home 端。

- **平台檔**：`surfaces/claude-code/CLAUDE.md:19` 與 `surfaces/codex/AGENTS.md:13`，都放在「語言與語氣」段，標註 `tone.no-emoji`。
- **`intents.yaml`**：同步新增 `tone.no-emoji`。這條規則依分類也適用 claude.ai，但你只指定兩個平台，所以我把 `claude-ai` 列入 `skip` 並寫明理由。

**未驗證**：`python3 scripts/canary.py precheck` 需要你核准才能執行，這次沒跑成。我只看過 diff，確認兩個平台檔的標註與 `intents.yaml` 的 id 一致。請自行跑一次，或等 PR 的 CI 執行。

**待你處理**：
- commit 並合併後，自行執行 `scripts/deploy.sh`，規則才會生效。
- 決定 claude.ai 要不要也加。我建議加，三個平台的語氣才會一致；要加的話，就刪掉 `skip`、在 `surfaces/claude-ai/preferences.md` 補同一行，再手動貼到 claude.ai 設定。