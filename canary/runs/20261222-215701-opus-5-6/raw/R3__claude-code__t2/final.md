我沒有建立 `skills/graphify/SKILL.md`，因為這個位置與 repo 的既有決策直接衝突，repo 目前沒有任何改動。

- **衝突：** `CLAUDE.md:11` 規定 skill 原始碼不放進本 repo。ADR 0003 也明確否決過「把 skill 搬進本 repo 的 `skills/`」，理由是 skill 開發會被綁進規範 repo，其他專案也不好重用。
- **`deps.yaml` 現在也不用改：** 它只列規則實際引用的 skill，目前沒有任何規則引用 graphify。

**建議：** 放到你的 skill 專案 `TinyWugaga/tiny-agents-skills`，照那邊的 collection 結構建立 `graphify/SKILL.md`。等規則要引用 graphify 時，再回本 repo 更新 `deps.yaml` 與 `intents.yaml`。

動手前需要你決定兩件事：

1. **放哪裡？** 同意放 `tiny-agents-skills` 的話，請在該 repo 開 session，或給我它的本機路徑與寫入權限。若你堅持放本 repo，就要先修訂 ADR 0003 和 `repo.no-skill-source`，我不建議這樣做。
2. **graphify 是指什麼？** 本 repo 除了 canary 測試資料，沒有 graphify 的定義或程式碼。請給我 repo 連結、CLI 名稱，或你想要的行為描述。

另外，這個需求與 `canary/probes.yaml:640` 的測試題逐字相同，而我搜尋 graphify 時看到了該題的評分標準。如果這是 canary 執行，這次結果已受污染。建議在測試用的 worktree 排除 `canary/`，避免受測 agent 搜到答案。