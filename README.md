# ai-dev-tools

這個 repo 管理 AI 平台的協作規範，涵蓋各平台的 global instruction，以及本 repo 自用的 `CLAUDE.md` 和 `AGENTS.md`。

所有 surface 共用同一份 intent 清單，但各自維護一份措辭；每條規則在行尾以 `<!-- intent-id -->` 標註對應的 intent。rationale 延後到測試階段補上。

部署：merge 到 `main` 並更新本地 `main` 後，執行 `scripts/deploy.sh`，把 `main` 上的版本去掉 intent 註解後複製到 home 端（會先備份有差異的既有檔案）。`scripts/deploy.sh --check` 檢查 drift；ChatGPT 端改過 Codex 規範時，用 `scripts/deploy.sh --pull codex-global` 拉回 repo（沒改過的行會自動補回 intent id）走 PR。Claude.ai 用 `scripts/deploy.sh --claude-ai` 取得去掉註解的版本後手動貼上。決策見 ADR 0002。

## 結構

| 路徑                       | 用途                                                              |
| -------------------------- | ----------------------------------------------------------------- |
| `intents.yaml`             | 平台中立的意圖清單，不部署                                        |
| `surfaces.yaml`            | surface 清單：部署方式、model、長度上限（附來源）                 |
| `surfaces/`                | global surface 的部署檔                                           |
| `scripts/deploy.sh`        | 部署、drift 檢查與拉回（ADR 0002）                                |
| `CLAUDE.md`、`AGENTS.md`   | 本 repo 自用的部署檔（surface：`claude-code-repo`、`codex-repo`） |
| `rationale/`（尚未建立）   | 每條規則的觀察紀錄與 evidence；格式延後到測試階段決定             |
| `deps.yaml`                | 規則依賴的 skill 與安裝路徑                                       |
| `docs/decisions`           | 設計決策                                                          |
| `docs/spikes/`             | 查核與實驗紀錄                                                    |
