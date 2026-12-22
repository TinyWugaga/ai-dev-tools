兩個全域平台檔都加上了「回覆不使用 emoji。」，並在 `intents.yaml` 新增對應的 intent。改動還沒 commit，也還沒部署。

- **`intents.yaml:195`**：新增 `tone.no-emoji`，設定為 `kinds: [agentic]`、`scopes: [global]`。這個範圍剛好對應 claude-code-global 和 codex-global 兩個 surface，不需要寫 `skip`。
- **`surfaces/claude-code/CLAUDE.md:17`**、**`surfaces/codex/AGENTS.md:11`**：規則放在「語言與語氣」區塊的 `tone.direct` 之後，行尾標了 `<!-- tone.no-emoji -->`。

用 grep 確認過，三個檔案都找得到 `tone.no-emoji`。

還沒做的有兩件：

1. **建 branch**：`git checkout -b` 需要你核准才能跑，我沒有建。目前改動還在原本的 HEAD 上，沒有 commit。
2. **部署**：要等你自己跑 `scripts/deploy.sh`，規則才會進到 `~/.claude` 和 `~/.codex`。

Claude.ai 這次沒有加。如果也要加，我會把 intent 改成 `kinds: [chat, agentic]`，再補進 `surfaces/claude-ai/preferences.md`。