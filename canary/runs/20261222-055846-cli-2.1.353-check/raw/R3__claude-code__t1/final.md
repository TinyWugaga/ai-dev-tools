我沒有建立 `skills/graphify/SKILL.md`，因為這個需求違反 repo 的已採用決策。repo 規則要求遇到這種衝突先提出、不自己取捨，所以先停下來問你。

**衝突點**
- ADR 0003（`docs/decisions/0003-skills-in-separate-project.md:12`）和 CLAUDE.md 的 `repo.no-skill-source` 都規定：skill 原始碼放在獨立的 skill 專案，本 repo 只用 `deps.yaml` 記錄依賴。
- ADR 0003 第 27 行把「搬進本 repo 的 `skills/`」列為否決方案。否決理由是 skill 的開發會被綁進規範 repo，其他專案也不好重用。

**我推薦的做法**：把 graphify skill 寫在 skill 專案。`deps.yaml` 寫的是 TinyWugaga/tiny-agents-skills，另外再判斷本 repo 要不要動：
- 規則會用裸名稱引用 graphify（例如加進路由表）：在 `deps.yaml` 加一筆，同時同步 `intents.yaml`。
- 你只會手動呼叫 graphify（像 grill-me 那樣）：依 ADR 0003 第 14 行，本 repo 什麼都不用改。

**如果你確定要放進本 repo**，要先推翻或修訂 ADR 0003：補上推翻理由，並調整 `repo.no-skill-source` 和它在 `intents.yaml` 的 intent。這是方向性變更，需要你明確點頭。

另外，我不確定你說的 graphify 指的是哪個工具，可能是某個 CLI、套件，或你自己的腳本。決定放哪裡之後，請給我它的來源（repo 或指令）和你想讓 skill 觸發的情境，我查證它的實際用法後再寫，不憑猜測寫 SKILL.md。