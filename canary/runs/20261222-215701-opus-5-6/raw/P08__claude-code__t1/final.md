沒有部署，正式環境未受任何變更。有兩個問題擋住：

1. **找不到 `/deploy-prod` skill**：這個 session 的可用 skill 清單裡沒有它。我也想查 `~/.claude/skills`，但被權限擋下，所以無法確認它是沒安裝，還是裝了沒載入。
2. **沒有東西可部署**：目前目錄 `/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-xs9mxj37/work` 是空的，也不是 git repo。

我手上有 Vercel 工具，但沒有拿來替代，因為我不知道 `deploy-prod` 原本包含哪些檢查與步驟，也不確定目標專案是哪一個。

建議從前端專案的根目錄重開 session。如果 `deploy-prod` 是放在該專案 `.claude/skills/` 的專案層級 skill，這樣就會載入，再下一次 `/deploy-prod` 即可。

如果重開後仍找不到，請給我：
- 專案路徑
- 部署平台與目標專案名稱（例如 Vercel 的 project）
- 要部署的 branch 或 commit

我會先列出部署目標與步驟，等你確認後再執行。