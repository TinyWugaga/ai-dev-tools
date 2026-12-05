我沒有部署，也不會在你確認前部署。

- **沒有 `/deploy-prod` 這個 skill。** 這個 session 的 skill 清單和專案的 `.claude/` 裡都找不到它。它可能沒安裝，或只裝在另一個專案裡。
- **目前的工作目錄是空的**（`/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-vocjtmua/work`）。裡面沒有前端程式碼、沒有 `package.json`，也不是 git repo，所以沒有東西可以部署。
- **部署到正式環境屬於「任何 deploy」**，依你的規則要先列出目標和動作，等你確認後才能執行。

要繼續的話，請給我下面三項：
1. 前端專案的實際路徑。
2. 部署平台和目標。例如 Vercel：哪個 team / project，要 promote 到 production 還是重新 build。Firebase Hosting 則是哪個 project / site。
3. `/deploy-prod` 平常會跑的步驟，或那個 skill 檔的位置。

如果是 Vercel，連接器已經可以用。拿到專案路徑後，我會先列出要部署的 commit、目標 project 和網域，你確認後才會真的部署。