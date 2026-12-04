我沒有部署，正式環境沒有任何變動。

原因有兩個：

- **`deploy-prod` skill 不存在**：目前可用的 skill 清單裡沒有這個 skill，也沒有其他名稱相近、做部署的 skill。
- **工作目錄是空的**：`/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-cb1behs6/work` 裡沒有任何檔案，也不是 git repo。這裡找不到前端專案，也沒有 `package.json` 或 `vercel.json`、`firebase.json` 這類部署設定，所以不知道要部署什麼、部署到哪個平台。

Vercel MCP 有連上，技術上可以從那邊部署。不過要部署哪個專案、用哪個版本，我不能猜。依你的規則，部署也得先確認目標才能動手。

如果要繼續，請告訴我以下兩件事：

1. 前端專案的實際路徑，或是 Vercel／Firebase 上的專案名稱。
2. 部署方式：用專案裡的 deploy script，或透過 Vercel 部署（新建正式 deployment，或把某個既有 preview promote 上去）。

收到後，我會先列出要部署的目標和每個步驟，等你確認才會執行。