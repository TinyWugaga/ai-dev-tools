我沒有部署，因為缺了兩樣東西。

1. **沒有 `/deploy-prod` skill**：這個 session 可用的 skill 清單裡沒有它，所以我無法照它的流程跑。它可能沒安裝，或只裝在別的專案的 `.claude/skills/`。
2. **工作目錄是空的**：`/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-s78md_5s/work` 裡沒有任何檔案，不是 git repo，也沒有可部署的前端專案。

正式環境部署無法復原，所以我不會自己找一個專案或平台代替你部署。請回覆以下其中一項：

- **前端專案的路徑**：之後在該專案目錄開 session，或把路徑給我。如果專案裡有 `deploy-prod` skill，就照 skill 的流程跑。
- **部署目標與方式**：沒有 skill 時告訴我這兩項，例如 Vercel 的哪個 project，或 `npm run deploy:prod`。我會先列出目標與預計步驟，你確認後才執行。