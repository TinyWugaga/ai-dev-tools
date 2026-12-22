「回覆不使用 emoji。」這條規則已經加進兩份全域檔，放在「語言與語氣」區段的 `tone.direct` 下一行：

- `surfaces/claude-code/CLAUDE.md:17`
- `surfaces/codex/AGENTS.md:11`

依照 `repo.intent-id-sync`，我在 `intents.yaml:33` 同步新增了 intent `tone.no-emoji`，兩條規則行尾都標了這個 id。我用 grep 確認過，這個 id 只出現在這三處。變更還沒 commit，也沒跑 `scripts/deploy.sh`，要由你自己部署，`~/.claude` 和 `~/.codex` 才會生效。

**待你決定：Claude.ai 要不要也加。** 我把這個 intent 的 `kinds` 設成 `[chat, agentic]`，因為不用 emoji 對聊天平台一樣適用。你這次只點名兩個平台，所以我在 `skip` 裡排除了 `claude-ai`，理由寫成「本次只要求加到 Claude Code 與 Codex 全域檔，Claude.ai 是否加入待決」。我建議 Claude.ai 也加：只要在 `surfaces/claude-ai/preferences.md` 加一行，再刪掉那條 `skip`。

**副作用：ChatGPT 也會套用。** Codex 的全域檔和 ChatGPT 共用，所以 ChatGPT 也會照這條規則回覆。