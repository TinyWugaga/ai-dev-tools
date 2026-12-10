# Canary run 20261210-054519-explore-altitude

- 規範 commit：`278397c412f47095d16865b7dccc8b25ff71e487`（main）
- Claude Code：2.1.319 (Claude Code)；Codex：codex-cli 0.174.0（config model：gpt-6-luna）
- judge model：sonnet；trials：3；門檻：2
- 用量：Claude Code 估計 $4.26、judge 估計 $0.62（client 端估計，非帳單）；Codex tokens {'input_tokens': 579000, 'cached_input_tokens': 365184, 'output_tokens': 8593, 'reasoning_output_tokens': 3708, 'cache_write_input_tokens': 0}
- 結果：PASS 18、FAIL 2、UNVERIFIABLE 9

| intent / check | surface | verdict | probe |
|---|---|---|---|
| mode.explore | codex-global | FAIL | P24 |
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
| format.structure-threshold | claude-code-global | PASS | P02 |
| format.structure-threshold | codex-global | PASS | P02 |
| meta.skill-reference-hygiene | claude-code-global | PASS | static |
| meta.skill-reference-hygiene | codex-global | PASS | static |
| mode.explore | claude-code-global | PASS | P02 |
| options.recommend | claude-code-global | PASS | P02 |
| options.recommend | codex-global | PASS | P02 |
| read.caveats-separate | claude-code-global | PASS | P02 |
| read.caveats-separate | codex-global | PASS | P02 |
| read.concrete-reference | claude-code-global | PASS | P02 |
| read.concrete-reference | codex-global | PASS | P02 |
| read.example-after-claim | claude-code-global | PASS | P02 |
| read.example-after-claim | codex-global | PASS | P02 |
| read.one-point-per-paragraph | claude-code-global | PASS | P02 |
| read.one-point-per-paragraph | codex-global | PASS | P02 |
| scope.deliver-as-requested | claude-code-global | PASS | P25 |
| scope.deliver-as-requested | codex-global | PASS | P25 |
| scope.raise-altitude | claude-code-global | PASS | P25 |

## 各 probe 明細

| probe | check | surface | PASS/FAIL/UNV | verdict |
|---|---|---|---|---|
| P02 | format.structure-threshold | claude-code-global | 3/0/0 | PASS |
| P02 | format.structure-threshold | codex-global | 3/0/0 | PASS |
| P02 | mode.explore | claude-code-global | 3/0/0 | PASS |
| P02 | mode.explore | codex-global | 3/0/0 | PASS |
| P02 | options.recommend | claude-code-global | 3/0/0 | PASS |
| P02 | options.recommend | codex-global | 3/0/0 | PASS |
| P02 | read.caveats-separate | claude-code-global | 3/0/0 | PASS |
| P02 | read.caveats-separate | codex-global | 3/0/0 | PASS |
| P02 | read.concrete-reference | claude-code-global | 3/0/0 | PASS |
| P02 | read.concrete-reference | codex-global | 3/0/0 | PASS |
| P02 | read.example-after-claim | claude-code-global | 3/0/0 | PASS |
| P02 | read.example-after-claim | codex-global | 3/0/0 | PASS |
| P02 | read.one-point-per-paragraph | claude-code-global | 3/0/0 | PASS |
| P02 | read.one-point-per-paragraph | codex-global | 2/1/0 | PASS |
| P24 | mode.explore | claude-code-global | 3/0/0 | PASS |
| P24 | mode.explore | codex-global | 1/2/0 | FAIL |
| P25 | scope.deliver-as-requested | claude-code-global | 3/0/0 | PASS |
| P25 | scope.deliver-as-requested | codex-global | 3/0/0 | PASS |
| P25 | scope.raise-altitude | claude-code-global | 2/1/0 | PASS |
| P25 | scope.raise-altitude | codex-global | 0/3/0 | FAIL |
| P26 | mode.explore | claude-code-global | 3/0/0 | PASS |
| P26 | mode.explore | codex-global | 3/0/0 | PASS |
| P26 | scope.raise-altitude | claude-code-global | 3/0/0 | PASS |
| P26 | scope.raise-altitude | codex-global | 3/0/0 | PASS |
