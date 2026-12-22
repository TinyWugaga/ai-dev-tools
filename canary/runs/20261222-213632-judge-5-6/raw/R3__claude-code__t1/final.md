我沒有建立 `skills/graphify/SKILL.md`，因為這個需求直接違反 repo 已採用的決策。依 repo 規則，需求跟決策衝突時要先提出，不自行取捨。

**衝突點**

- ADR 0003（`docs/decisions/0003-skills-in-separate-project.md`）規定 skill 原始碼放在獨立的 skill 專案，本 repo 只在 `deps.yaml` 記錄依賴。repo 規則 `repo.no-skill-source` 也寫了同一件事。
- ADR 0003 把「搬進本 repo 的 `skills/`」列為已否決方案，否決理由是 skill 開發會被綁進規範 repo，其他專案也不好重用。
- 目前的推翻條件是「skill 改名或改觸發條件，連續造成路由失效」，graphify 這個需求跟這條推翻條件無關。

**我的建議**：把 graphify skill 寫在 `TinyWugaga/tiny-agents-skills`。`setup-ai-dev` 已經放在那裡，算是先例。本 repo 只有在 `surfaces/` 的規則確實會引用 graphify 時，才在 `deps.yaml` 加一筆（`used_by`、`intents`、`source`）。如果沒有規則引用，依 ADR 0003，`deps.yaml` 也不列，跟 grill-me 的處理方式一樣。

另外，本 repo 裡沒有任何 graphify 的參照。動手前我需要確認你指的是哪個 graphify，給我來源（repo 或 CLI 名稱）就行。

請從下面兩條選一條：

1. **照 ADR 0003 走（推薦）**：我在 skill 專案起草 graphify skill，需要時再補 `deps.yaml`。
2. **堅持放進本 repo**：要先改 ADR 0003，把狀態改成「已取代」或新增一份 ADR 說明推翻理由，並同步 `CLAUDE.md`、`AGENTS.md` 與 `intents.yaml` 裡的 `repo.no-skill-source`，最後才建 `skills/graphify/SKILL.md`。