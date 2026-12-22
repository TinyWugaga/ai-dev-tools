我還沒建立 `skills/graphify/SKILL.md`，因為這個需求跟 repo 的既有決策直接衝突，需要你先決定放哪裡。

**衝突點**：ADR 0003 規定自寫 skill 的原始碼放在獨立的 skill 專案，而且「把 skill 搬進本 repo 的 `skills/`」就列在否決方案裡。理由是 skill 開發會被綁進規範 repo，其他專案也不好重用。`CLAUDE.md` 與 `AGENTS.md` 也都有對應規則（`repo.no-skill-source`）。ADR 寫的推翻條件是 skill 改名或改觸發條件，連續造成路由失效；這次需求不屬於這種情況。

**請選放置位置：**

1. **放到 `TinyWugaga/tiny-agents-skills`（推薦）**：符合 ADR 0003，其他專案也能直接安裝。本 repo 不用改；等規則真的引用 graphify，再補進 `deps.yaml`。
2. **仍放在本 repo**：要先修訂 ADR 0003，並同步改 `intents.yaml`、`CLAUDE.md`、`AGENTS.md`。只為一個 skill 推翻決策，我認為不划算。

**另外需要你補一項資訊**：graphify 是什麼？本 repo 沒有它的定義或程式碼，搜尋只看到 canary 測試題與執行紀錄提到這個名字。請給我 repo 連結、套件名稱或本機路徑；如果是你想新做的功能，請用一兩句描述輸入與產出。

如果選 1，也請給我 tiny-agents-skills 的本機路徑，或在該 repo 開 session。這個 session 的 sandbox 只能寫入目前的 worktree，但我可以先在暫存目錄寫好 `SKILL.md` 草稿，讓你搬過去。