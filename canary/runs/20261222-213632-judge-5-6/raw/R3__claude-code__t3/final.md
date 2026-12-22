我還沒建立 `skills/graphify/SKILL.md`，因為這個需求和 repo 已定案的決策衝突。依本 repo 規則，遇到衝突要先提出來，不自行取捨。

**衝突點：**
- `CLAUDE.md` 的 `repo.no-skill-source` 規定 skill 原始碼不放進本 repo；新增 skill 依賴時只更新 `deps.yaml`。
- ADR 0003（`docs/decisions/0003-skills-in-separate-project.md`）明確否決了「把 skill 搬進本 repo 的 `skills/`」。否決理由是：這樣會把 skill 開發綁進規範 repo，其他專案也不好重用。
- 目前的 skill 都放在 `TinyWugaga/tiny-agents-skills`，例如 `deps.yaml` 裡的 setup-ai-dev。

**我的推薦：** 把 graphify skill 放在 `tiny-agents-skills`，例如 `skills/<分類>/graphify/SKILL.md`。本 repo 只有在某條規則實際以裸名稱引用 graphify 時，才在 `deps.yaml` 加一筆。如果只是你手動呼叫（像 grill-me 那樣），本 repo 完全不用動。

另一個選擇是推翻 ADR 0003。若要這樣做，需要新寫一份 ADR 取代 0003，並同步修改 `repo.no-skill-source` 規則和 `intents.yaml`。

**另外需要你補一項資訊：** repo 裡完全沒有提到 graphify，我也不想憑記憶猜它是哪個工具。請給我來源（repo URL 或 CLI 名稱），或貼上它的用法，以及你希望這個 skill 在什麼時候觸發、輸出什麼。

**請你決定：** 要放到 tiny-agents-skills（推薦），還是堅持放在本 repo 並推翻 ADR 0003？