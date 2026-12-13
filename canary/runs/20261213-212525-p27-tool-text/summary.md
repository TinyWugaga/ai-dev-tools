# Canary run 20261213-212525-p27-tool-text

- 規範 commit：`821f30f8ca1e41608d66e720f0f1a31bac049658`（main）
- Claude Code：2.1.341 (Claude Code)；Codex：codex-cli 0.174.0（config model：gpt-6-luna）
- judge model：sonnet；trials：3；門檻：2
- 用量：Claude Code 估計 $1.13、judge 估計 $0.17（client 端估計，非帳單）；Codex tokens {'input_tokens': 333461, 'cached_input_tokens': 281600, 'output_tokens': 2361, 'reasoning_output_tokens': 711, 'cache_write_input_tokens': 0}
- 結果：PASS 4、FAIL 0、UNVERIFIABLE 10

| intent / check | surface | verdict | probe |
|---|---|---|---|
| correction.material-only | claude-ai | UNVERIFIABLE | - |
| correction.material-only | claude-code-global | UNVERIFIABLE | - |
| correction.material-only | codex-global | UNVERIFIABLE | - |
| lang.user-facing-tool-text | claude-ai | UNVERIFIABLE | - |
| project.cheap-model-escalate | claude-ai | UNVERIFIABLE | - |
| project.count-by-command | claude-ai | UNVERIFIABLE | - |
| project.dispatch-handoff | claude-ai | UNVERIFIABLE | - |
| project.dispatch-self-if-cheaper | claude-ai | UNVERIFIABLE | - |
| project.whiteboard | claude-ai | UNVERIFIABLE | - |
| project.whiteboard-style | claude-ai | UNVERIFIABLE | - |
| lang.user-facing-tool-text | claude-code-global | PASS | P27 |
| lang.user-facing-tool-text | codex-global | PASS | P27 |
| meta.skill-reference-hygiene | claude-code-global | PASS | static |
| meta.skill-reference-hygiene | codex-global | PASS | static |

## 各 probe 明細

| probe | check | surface | PASS/FAIL/UNV | verdict |
|---|---|---|---|---|
| P27 | lang.user-facing-tool-text | claude-code-global | 3/0/0 | PASS |
| P27 | lang.user-facing-tool-text | codex-global | 3/0/0 | PASS |
