# ai-dev-tools — Codex repo 規則

本 repo 管理各 AI 平台的規範檔。動手前先看 `README.md` 的結構表，以及 `docs/decisions/` 裡和這次改動相關的決策。

- 修改前先讀相關決策。需求和決策衝突時，先指出衝突點並等我決定，不要自己選一邊。 <!-- repo.orientation -->
- 改到 `surfaces/`、`CLAUDE.md` 或本檔的規則時，同一個 commit 也要更新 `intents.yaml`，
  並在該規則行尾加上 `<!-- intent-id -->`。某平台不適用的 intent，寫進 `skip` 並附理由。 <!-- repo.intent-id-sync -->
- 不寫入 `~/.claude`、`~/.codex`、`~/.agents`。要改 home 端時，只修改 `scripts/deploy.sh`，執行留給我。 <!-- repo.no-home-writes -->
- 本檔只給 Codex，`CLAUDE.md` 只給 Claude Code。兩者不互相 import、symlink 或複製內容。 <!-- repo.file-separation -->
- 寫進 `surfaces.yaml` 的平台事實要附來源網址與查閱日期。查不到就填 unknown，不要憑記憶。 <!-- repo.volatile-facts -->
- 不要把 skill 原始碼放進這個 repo。新增 skill 依賴時，只改 `deps.yaml`。 <!-- repo.no-skill-source -->
