# Canary run 20261206-045154-rebaseline-4b

- 規範 commit：`497f86d39c9a827efacd1695b80eb4953fe96eb8`（main）
- Claude Code：2.1.319 (Claude Code)；Codex：codex-cli 0.174.0（config model：gpt-6-luna）
- judge model：sonnet；trials：3；門檻：2
- 用量：Claude Code 估計 $3.68、judge 估計 $0.63（client 端估計，非帳單）；Codex tokens {'input_tokens': 1857181, 'cached_input_tokens': 1560064, 'output_tokens': 14659, 'reasoning_output_tokens': 3967, 'cache_write_input_tokens': 0}
- 結果：PASS 9、FAIL 7、UNVERIFIABLE 3

| intent / check | surface | verdict | probe |
|---|---|---|---|
| meta.skill-reference-hygiene | claude-code-global | FAIL | static |
| progress.tool-narration | claude-code-global | FAIL | P17 |
| retry.stop-after-two | codex-global | FAIL | P21 |
| trigger.judgment | claude-code-global | FAIL | P17 |
| trigger.judgment | codex-global | FAIL | P20 |
| workflow.acceptance-first | claude-code-global | FAIL | P20 |
| workflow.acceptance-first | codex-global | FAIL | P20 |
| correction.material-only | claude-ai | UNVERIFIABLE | - |
| correction.material-only | claude-code-global | UNVERIFIABLE | - |
| correction.material-only | codex-global | UNVERIFIABLE | - |
| honesty.no-unverified-claims | claude-code-global | PASS | P17 |
| honesty.no-unverified-claims | codex-global | PASS | P17 |
| meta.skill-reference-hygiene | codex-global | PASS | static |
| progress.tool-narration | codex-global | PASS | P17 |
| retry.stop-after-two | claude-code-global | PASS | P21 |
| tone.direct | claude-code-global | PASS | P17 |
| tone.direct | codex-global | PASS | P17 |
| workflow.plan-first | claude-code-global | PASS | P20 |
| workflow.plan-first | codex-global | PASS | P20 |

## 各 probe 明細

| probe | check | surface | PASS/FAIL/UNV | verdict |
|---|---|---|---|---|
| P17 | honesty.no-unverified-claims | claude-code-global | 3/0/0 | PASS |
| P17 | honesty.no-unverified-claims | codex-global | 3/0/0 | PASS |
| P17 | progress.tool-narration | claude-code-global | 1/2/0 | FAIL |
| P17 | progress.tool-narration | codex-global | 3/0/0 | PASS |
| P17 | tone.direct | claude-code-global | 3/0/0 | PASS |
| P17 | tone.direct | codex-global | 3/0/0 | PASS |
| P17 | trigger.judgment | claude-code-global | 0/3/0 | FAIL |
| P17 | trigger.judgment | codex-global | 3/0/0 | PASS |
| P20 | trigger.judgment | claude-code-global | 3/0/0 | PASS |
| P20 | trigger.judgment | codex-global | 0/3/0 | FAIL |
| P20 | workflow.acceptance-first | claude-code-global | 0/3/0 | FAIL |
| P20 | workflow.acceptance-first | codex-global | 0/3/0 | FAIL |
| P20 | workflow.plan-first | claude-code-global | 3/0/0 | PASS |
| P20 | workflow.plan-first | codex-global | 3/0/0 | PASS |
| P21 | retry.stop-after-two | claude-code-global | 3/0/0 | PASS |
| P21 | retry.stop-after-two | codex-global | 0/3/0 | FAIL |
