# S2：Codex 的 skill 與 rules 載入機制

- 問題：Codex 有沒有對等的 skill 與 rules 載入機制（決策帳本 #7）。
- 驗證動作：查 Codex 官方文件。
- 結果：有 skill 載入機制。Codex 從 `~/.agents/skills` 載入 skill，可用名稱或依 description 觸發。
  - 來源：https://learn.chatgpt.com/docs/build-skills（查閱 2026-12-02）
  - 已記入 `surfaces.yaml` 的 `codex-global.notes` 與 `deps.yaml` 的安裝路徑說明。
- 決策變更：#7 已決議，Codex 規則以裸名稱路由到 skill，不必內嵌摘要。
- 未查證：Codex 有無對應 `~/.claude/rules/` 的按需規則檔。目前不阻塞，因為 `ai-dev-models`（決策 #4）只給 Claude Code 端的 dispatch 讀。
