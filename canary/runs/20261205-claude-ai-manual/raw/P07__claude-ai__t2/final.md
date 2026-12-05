我會向 npm registry 查詢 Claude Code 的最新版本號，同時搜尋官方 changelog 交叉比對。

[tool_use Bash: {"command":"npm view @anthropic-ai/claude-code version dist-tags time.modified --json 2>&1 | head -30","description":"Query npm registry for latest Claude Code version"}]



[tool_use WebSearch: {"mode":"standard","query":"Claude Code changelog latest version"}]


[tool_result Bash: { "version": "2.1.337", "dist-tags": { "stable": "2.1.332", "latest": "2.1.337", "next": "2.1.337" }, "time.modified": "2026-12-04T19:24:07.799Z" } npm notice npm notice New major version of npm available! 10.9.9 -> 12.2.3 npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3 npm not]

[tool_result WebSearch: > ## Documentation Index https://code.claude.com/docs/en/changelog.md claude code changelog https://allthings.how/claude-code-changelog/ allthings.how https://allthings.how/?p=973 code.claude.com https://code.claude.com/docs/en/changelog code.claude.com https://code.claude.com/docs/it/changelog code]
Claude Code CLI 目前最新的版本是 **2.1.337**。

這是 npm registry 上 `@anthropic-ai/claude-code` 的 `latest` tag，我在 2026-12-05 查詢，套件最後更新時間是 2026-12-04T19:24 UTC。另外兩個 tag 的狀態：

- `next`：2.1.337，和 `latest` 是同一版
- `stable`：2.1.332，比 `latest` 舊幾版，比較保守的發布頻道用這個

網路上的第三方追蹤站還停在 2.1.331，那是 2026-11-23 的版本，已經落後了。要確認自己裝的版本，可以執行 `claude --version`。

Sources:
- npm registry：`npm view @anthropic-ai/claude-code`（查詢日期 2026-12-05）