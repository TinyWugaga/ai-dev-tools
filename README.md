# ai-dev-tools

這個 repo 管理 AI 平台的協作規範，涵蓋各平台的 global instruction，以及本 repo 自用的 `CLAUDE.md` 和 `AGENTS.md`。

所有 surface 共用同一份 intent 清單，但各自維護一份措辭；每條規則在行尾以 `<!-- intent-id -->` 標註對應的 intent。rationale 延後到測試階段補上。

部署：執行 `scripts/link.sh` 建立 symlink（會先備份既有檔案），`scripts/link.sh --check` 檢查狀態；Claude.ai 用 `scripts/link.sh --claude-ai` 取得去掉註解的版本後手動貼上。

## 結構

| 路徑                       | 用途                                                              |
| -------------------------- | ----------------------------------------------------------------- |
| `intents.yaml`             | 平台中立的意圖清單，不部署                                        |
| `surfaces.yaml`            | surface 清單：部署方式、model、長度上限（附來源）                 |
| `surfaces/`                | global surface 的部署檔                                           |
| `CLAUDE.md`、`AGENTS.md`   | 本 repo 自用的部署檔（surface：`claude-code-repo`、`codex-repo`） |
| `rationale/<surface>.yaml` | 每條規則的逐字原文、狀態、觀察紀錄與 evidence                     |
| `deps.yaml`                | 規則依賴的 skill 與安裝路徑                                       |
| `docs/decisions`           | 設計決策                                                          |
| `docs/spikes/`             | 查核與實驗紀錄                                                    |
