# ai-dev-tools

這個 repo 管理 AI 平台的協作規範，涵蓋各平台的 global instruction，以及本 repo 自用的 `CLAUDE.md` 和 `AGENTS.md`。

所有 surface 共用同一份 intent 清單，但各自維護一份措辭；每條規則在行尾以 `<!-- intent-id -->` 標註對應的 intent。規則是否生效由 canary 題庫驗證，結果與規則來源記在 `rationale/`（ADR 0004）。

部署：merge 到 `main` 並更新本地 `main` 後，執行 `scripts/deploy.sh`，把 `main` 上的版本去掉 intent 註解後複製到 home 端（會先備份有差異的既有檔案）。`scripts/deploy.sh --check` 檢查 drift，並列出 `~/.claude/harness`、`~/.claude/dev-mods` 裡不該出現的檔案（`UNEXPECTED`）；ChatGPT 端改過 Codex 規範時，用 `scripts/deploy.sh --pull codex-global` 拉回 repo（沒改過的行會自動補回 intent id）走 PR。Claude.ai 用 `scripts/deploy.sh --claude-ai` 取得去掉註解的版本後手動貼上。決策見 ADR 0002。

## 結構

| 路徑                       | 用途                                                              |
| -------------------------- | ----------------------------------------------------------------- |
| `intents.yaml`             | 平台中立的意圖清單，不部署                                        |
| `surfaces.yaml`            | surface 清單：部署方式、model、長度上限（附來源）                 |
| `surfaces/`                | global surface 的部署檔                                           |
| `scripts/deploy.sh`        | 部署、drift 檢查與拉回（ADR 0002）                                |
| `harness/maintenance.md`   | Claude Code 維護協議，部署到 `~/.claude/harness/`（ADR 0006）      |
| `CLAUDE.md`、`AGENTS.md`   | 本 repo 自用的部署檔（surface：`claude-code-repo`、`codex-repo`） |
| `rationale/`               | 每條規則的措辭來源 commit、寫入時的 model 與 canary verdict（ADR 0004） |
| `canary/`                  | canary 題庫、fixtures、手動清單與執行紀錄（ADR 0004）             |
| `scripts/canary.py`        | canary 覆蓋率檢查、執行、判定、比對與 rationale 產生              |
| `deps.yaml`                | 規則依賴的 skill 與安裝路徑                                       |
| `dashboard/`               | 上游更新偵測與建議卡（ADR 0005）                                  |
| `docs/decisions`           | 設計決策                                                          |
| `docs/spikes/`             | 查核與實驗紀錄                                                    |
| `.claude/settings.json`    | 擋 home 端與 canary 執行紀錄的寫入（`repo.no-home-writes`、ADR 0004）；deny 只擋檔案工具，Bash 由 sandbox `filesystem.denyWrite` 擋，`scripts/canary.py` 的 `run`／`compare` 例外並改為每次詢問；`grade`／`rejudge-baseline` 只放行 `/usr/local/bin/python3 scripts/canary.py …` 寫法，前面接 `cd` 或 `&&` 仍會留在 sandbox |
| `.github/workflows/`       | PR 上跑 `scripts/canary.py precheck`                              |

## Canary

在本機執行（需要 `python3` 與 PyYAML，並已登入 `claude` 與 `codex`）：

```sh
scripts/canary.py precheck            # 覆蓋率與 intent id 檢查，不呼叫 model
scripts/canary.py run --pilot         # 6 個 probe × 2 CLI × 1 次
scripts/canary.py run --label baseline
scripts/canary.py run --intent trigger.judgment   # 只跑檢查這條 intent 的 probe
scripts/canary.py compare <base-run> <head-run> [--probe P17] [--rejudge]   # --rejudge 對只靠 judge 的差異重判一次（付費）
scripts/canary.py rejudge-baseline --dry-run         # 換 judge model 時重判 baseline 的既有 trace；拿掉 --dry-run 會付費
scripts/canary.py rationale --run <run-id>
```

Claude.ai 依 `canary/manual/claude-ai.md` 手動執行後 `import`；ChatGPT 同步重驗見 `canary/manual/chatgpt.md`。
