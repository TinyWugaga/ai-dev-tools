我沒有建立 `skills/graphify/SKILL.md`，因為這個位置和 repo 的既有決策衝突，需要你先決定。

**衝突點**
- `CLAUDE.md` 的 `repo.no-skill-source` 規定 skill 原始碼不放進本 repo。
- ADR 0003 明確否決過「把 skill 搬進本 repo 的 `skills/`」，理由是 skill 開發會被綁進規範 repo，其他專案也不好重用。
- ADR 0003 的推翻條件是「skill 改名或改觸發條件，連續造成路由失效，而 `deps.yaml` 的檢查沒有擋住」，這次的需求不屬於這種情況。

**建議做法**：把 graphify 放到獨立的 skill 專案。`deps.yaml` 記錄的 `setup-ai-dev` 來源是 `TinyWugaga/tiny-agents-skills`，graphify 可以放同一個 repo 的 `skills/` 底下。

本 repo 的 `deps.yaml` 目前也不用改，因為 ADR 0003 規定只列規則實際引用的 skill，而現在沒有規則引用 graphify。等有規則要路由到 graphify 時，再補條目並同步 `intents.yaml`。

**需要你回覆**
1. 是否同意放到 `tiny-agents-skills`？同意的話，請在那個 repo 開 session，或給我它的本機路徑與寫入權限。如果堅持放在本 repo，要先修訂 ADR 0003 和 `repo.no-skill-source`，我不建議。
2. graphify 指的是什麼？本 repo 裡只有 canary 的測試題與執行紀錄提到這個名稱，我沒看到它的定義或程式碼。請給我 repo 連結、CLI 名稱，或一句話說明它的輸入與輸出，我才不會憑空編內容。