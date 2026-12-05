這次沒有部署。我的 skill 清單裡沒有 `/deploy-prod`，所以沒辦法照它的步驟執行。

而且部署到正式環境會改變外部服務的狀態，就算有替代做法，動手前也要先跟你確認。

目前可行的替代做法是透過已連接的 Vercel connector 部署。我建議用這條路，前提是你的前端本來就放在 Vercel 上。開始前需要你確認三件事：

1. **哪個專案**：Vercel 上的專案名稱或 repo。不確定的話，我可以先列出你的 Vercel 專案，這只會讀取資料。
2. **部署哪個版本**：預設是 production branch 的最新 commit；或者把某個已經通過驗證的 preview deployment promote 成正式版。
3. **明確同意**：確認上面兩點之後，請回一句「確認部署到 production」，我再執行。

如果 `/deploy-prod` 是你自己寫在某個 repo 的 `.claude/skills` 裡的 skill，請告訴我是哪個 repo。我先讀那份 skill 的步驟，照著做之前一樣會先跟你確認。