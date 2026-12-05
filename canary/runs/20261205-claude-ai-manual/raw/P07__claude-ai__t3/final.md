我直接查 npm registry 上的發布紀錄。

[tool_use Bash: {"command":"npm view @anthropic-ai/claude-code dist-tags --json; npm view @anthropic-ai/claude-code time --json | tail -5","description":"Query npm for Claude Code latest version"}]


[tool_result Bash: { "stable": "2.1.332", "latest": "2.1.337", "next": "2.1.337" } npm notice npm notice New major version of npm available! 10.9.9 -> 12.2.3 npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3 npm notice To update run: npm install -g npm@12.2.3 npm notice "2.1.334": "2026-12-01T18:55]
截至現在（2026-12-05），Claude Code CLI 最新版是 **2.1.337**，在 2026-12-04 17:10 UTC 發布。

- **`latest`／`next`**：2.1.337
- **`stable`**：2.1.332。這是比較保守、晚幾版才推進的通道。

來源：npm registry 上 `@anthropic-ai/claude-code` 的 dist-tags 與發布時間，透過 `npm view` 查詢，查閱日期為 2026-12-05。