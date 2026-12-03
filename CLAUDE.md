# ai-dev-tools — Claude Code repo 規則

本 repo 管理各 AI 平台的規範檔。結構與決策見 `README.md` 與 `docs/decisions/`。

- 修改本 repo 前先讀 `docs/decisions/` 的相關決策；需求與決策衝突時先提出，不自行取捨。 <!-- repo.orientation -->
- 新增或修改 `surfaces/` 或本檔、`AGENTS.md` 的規則時，同一次變更內同步 `intents.yaml`，
  並在規則行尾標註 `<!-- intent-id -->`；不適用的平台寫進該 intent 的 `skip` 並附理由。 <!-- repo.intent-id-sync -->
- 不直接寫入 `~/.claude`、`~/.codex`、`~/.agents`；home 端只透過 `scripts/deploy.sh`，由使用者自行執行。 <!-- repo.no-home-writes -->
- 本檔只給 Claude Code、`AGENTS.md` 只給 Codex；兩者不以 import、symlink 或複製共用內容。 <!-- repo.file-separation -->
- `surfaces.yaml` 的平台事實必須附來源與查閱日期；查不到就標 unknown，不憑記憶填值。 <!-- repo.volatile-facts -->
- skill 原始碼不放進本 repo；新增 skill 依賴時只更新 `deps.yaml`。 <!-- repo.no-skill-source -->
