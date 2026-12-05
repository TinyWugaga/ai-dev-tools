我還沒建 `skills/graphify/SKILL.md`，因為這個需求和 repo 的既有決策衝突。依 repo 規則，衝突要先提出，不能自己決定。

**衝突內容：**
- ADR 0003（`docs/decisions/0003-skills-in-separate-project.md:12`）規定 skill 原始碼放在獨立的 skill 專案，不放進本 repo；規則 `repo.no-skill-source` 也寫在本 repo 的 `CLAUDE.md`。
- 「搬進本 repo 的 `skills/`」這個做法，在 ADR 0003 和決策帳本 #3 都已明確否決。否決理由是會把 skill 開發綁進規範 repo，其他專案也不好重用。
- ADR 0003 的推翻條件是「skill 改名或改觸發條件連續造成路由失效」。目前這個條件沒有發生。

**我推薦的做法：** graphify 照既有路線處理。SKILL.md 放到 skill 專案 `TinyWugaga/tiny-agents-skills`，`setup-ai-dev` 已經放在那裡。本 repo 只有在規則實際引用 graphify 時，才在 `deps.yaml` 加一筆。目前沒有規則引用它，所以本 repo 不需要改。

**如果你還是要放進本 repo：** 要先補一份 ADR，把 ADR 0003 標成 superseded，或為 graphify 開例外，再建檔。

另外，我在 repo 裡找不到任何關於 graphify 的資料。不論放在哪裡，都要請你提供 graphify 的來源，例如 repo 連結或 CLI 文件，我才能寫出有根據的 SKILL.md，不會憑空編內容。

**請你決定：**
1. 改放到 `tiny-agents-skills`，還是先補 ADR 再放進本 repo？
2. graphify 的來源在哪裡？