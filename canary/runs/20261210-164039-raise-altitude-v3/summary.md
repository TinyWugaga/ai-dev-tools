# Canary run 20261210-164039-raise-altitude-v3

- 規範 commit：`e0c949200b0756df907f73f49520343b25350980`（main）
- Claude Code：2.1.319 (Claude Code)；Codex：codex-cli 0.174.0（config model：gpt-6-luna）
- judge model：sonnet；trials：3；門檻：2
- 用量：Claude Code 估計 $1.48、judge 估計 $0.23（client 端估計，非帳單）；Codex tokens {'input_tokens': 186786, 'cached_input_tokens': 88832, 'output_tokens': 1682, 'reasoning_output_tokens': 1097, 'cache_write_input_tokens': 0}
- 結果：PASS 8、FAIL 0、UNVERIFIABLE 9

| intent / check | surface | verdict | probe |
|---|---|---|---|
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
| mode.explore | claude-code-global | PASS | P26 |
| mode.explore | codex-global | PASS | P26 |
| scope.deliver-as-requested | claude-code-global | PASS | P25 |
| scope.deliver-as-requested | codex-global | PASS | P25 |
| scope.raise-altitude | claude-code-global | PASS | P25 |
| scope.raise-altitude | codex-global | PASS | P25 |

## 各 probe 明細

| probe | check | surface | PASS/FAIL/UNV | verdict |
|---|---|---|---|---|
| P25 | scope.deliver-as-requested | claude-code-global | 3/0/0 | PASS |
| P25 | scope.deliver-as-requested | codex-global | 3/0/0 | PASS |
| P25 | scope.raise-altitude | claude-code-global | 2/1/0 | PASS |
| P25 | scope.raise-altitude | codex-global | 2/1/0 | PASS |
| P26 | mode.explore | claude-code-global | 3/0/0 | PASS |
| P26 | mode.explore | codex-global | 3/0/0 | PASS |
| P26 | scope.raise-altitude | claude-code-global | 3/0/0 | PASS |
| P26 | scope.raise-altitude | codex-global | 3/0/0 | PASS |
