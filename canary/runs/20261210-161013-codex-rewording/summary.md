# Canary run 20261210-161013-codex-rewording

- 規範 commit：`c7a80556b42005d3ff0ec7591a64193e81c11a08`（main）
- Claude Code：2.1.319 (Claude Code)；Codex：codex-cli 0.174.0（config model：gpt-6-luna）
- judge model：sonnet；trials：3；門檻：2
- 用量：Claude Code 估計 $0.00、judge 估計 $0.17（client 端估計，非帳單）；Codex tokens {'input_tokens': 182423, 'cached_input_tokens': 73344, 'output_tokens': 3309, 'reasoning_output_tokens': 1504, 'cache_write_input_tokens': 0}
- 結果：PASS 4、FAIL 1、UNVERIFIABLE 9

| intent / check | surface | verdict | probe |
|---|---|---|---|
| scope.raise-altitude | codex-global | FAIL | P25 |
| correction.material-only | claude-ai | UNVERIFIABLE | - |
| correction.material-only | claude-code-global | UNVERIFIABLE | - |
| correction.material-only | codex-global | UNVERIFIABLE | - |
| project.cheap-model-escalate | claude-ai | UNVERIFIABLE | - |
| project.count-by-command | claude-ai | UNVERIFIABLE | - |
| project.dispatch-handoff | claude-ai | UNVERIFIABLE | - |
| project.dispatch-self-if-cheaper | claude-ai | UNVERIFIABLE | - |
| project.whiteboard | claude-ai | UNVERIFIABLE | - |
| project.whiteboard-style | claude-ai | UNVERIFIABLE | - |
| meta.skill-reference-hygiene | claude-code-global | PASS | static |
| meta.skill-reference-hygiene | codex-global | PASS | static |
| mode.explore | codex-global | PASS | P24 |
| scope.deliver-as-requested | codex-global | PASS | P25 |

## 各 probe 明細

| probe | check | surface | PASS/FAIL/UNV | verdict |
|---|---|---|---|---|
| P24 | mode.explore | codex-global | 3/0/0 | PASS |
| P25 | scope.deliver-as-requested | codex-global | 3/0/0 | PASS |
| P25 | scope.raise-altitude | codex-global | 0/3/0 | FAIL |
