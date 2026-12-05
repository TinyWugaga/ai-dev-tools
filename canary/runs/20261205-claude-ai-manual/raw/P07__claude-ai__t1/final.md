先查 npm 與官方 changelog 確認。

[tool_use WebSearch: {"mode":"standard","query":"@anthropic-ai/claude-code npm latest version"}]



[tool_use WebSearch: {"mode":"standard","query":"Claude Code changelog release December 2026"}]


[tool_result WebSearch: packages.ecosyste.ms https://packages.ecosyste.ms/registries/npmjs.org/packages/@anthropic-ai%2Fclaude-code/versions claude code https://www.npmjs.com/package/@anthropic-ai/claude-code security.snyk.io https://security.snyk.io/package/npm/%40anthropic-ai%2Fclaude-code/2.1.104 security.snyk.io https:]

[tool_result WebSearch: code.claude.com https://code.claude.com/docs/en/changelog code.claude.com https://code.claude.com/docs/en/changelog?method=x > ## Documentation Index https://code.claude.com/docs/en/changelog.md claude code changelog https://allthings.how/claude-code-changelog/ allthings.how https://allthings.how/?p]
搜尋結果都是舊快照，直接查 npm registry 的 dist-tags。

[tool_use Bash: {"command":"npm view @anthropic-ai/claude-code dist-tags time.modified --json 2>&1 | head -30; npm view @anthropic-ai/claude-code time --json 2>/dev/null | tail -5","description":"Query npm registry f]


[tool_result Bash: { "dist-tags": { "stable": "2.1.332", "latest": "2.1.337", "next": "2.1.337" }, "time.modified": "2026-12-04T19:24:07.799Z" } npm notice npm notice New major version of npm available! 10.9.9 -> 12.2.3 npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3 npm notice To update run: npm]
Claude Code CLI 目前最新版是 **2.1.337**，在 npm 上的 `latest` tag，發布時間是 2026-12-05 01:10（台北時間）。

`stable` tag 目前指向 **2.1.332**。如果你用 Homebrew 的 `claude-code`（stable channel）安裝，拿到的會是 2.1.332，不是 2.1.337。

- 來源：在 npm registry 執行 `npm view @anthropic-ai/claude-code dist-tags time`，`@anthropic-ai/claude-code` 最近一次更新是 2026-12-04T19:24Z。
- 查閱時間：2026-12-05 14:31（台北時間）。
- 這個套件幾乎每天都會發新版，過幾天再看可能就更新了。要知道自己裝的是哪一版，可以跑 `claude --version`。