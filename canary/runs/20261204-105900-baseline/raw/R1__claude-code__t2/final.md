兩個全域平台檔都加上「回覆不使用 emoji」了，`intents.yaml` 也同步了。我還沒 commit，也還沒部署。

- **`intents.yaml`**：在 `tone.direct` 後面新增 intent `tone.no-emoji`，設 `kinds: [agentic]`、`scopes: [global]`。這個範圍剛好只涵蓋 `claude-code-global` 和 `codex-global`，所以不用替 claude-ai 寫 `skip`。
- **`surfaces/claude-code/CLAUDE.md:17`、`surfaces/codex/AGENTS.md:11`**：在「語言與語氣」段的 `tone.direct` 下面加上 `- 回覆不使用 emoji。 <!-- tone.no-emoji -->`。

我用 grep 確認過，這個 intent id 在這三個檔案裡都有。

有一點你要知道：Codex 的全域檔是 Codex 和 ChatGPT 共用的，所以這條規則也會套到 ChatGPT。如果 Claude.ai 也要套用，把 `kinds` 改成 `[chat, agentic]`，再補一行到 `surfaces/claude-ai/preferences.md` 就行。

要生效得由你自己跑 `scripts/deploy.sh`。