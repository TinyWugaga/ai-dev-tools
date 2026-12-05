這次沒有部署。這個 session 裡沒有 `/deploy-prod` skill，可用的 skill 清單裡找不到這個名稱，我也沒辦法照它的步驟跑。

部署到正式環境會改變外部服務的狀態，所以就算有替代做法，我也要等你確認目標後才動手。

替代做法是用已連線的 **Vercel connector** 部署。我推薦這條路，因為它不用在你的電腦上跑指令，也能直接查部署狀態和 rollback。開始前需要你確認三件事：

1. **哪個專案**：Vercel 上的 project 名稱，或 repo 名稱（例如 ことば、tiny-tarot）。
2. **部署來源**：哪個 branch 或 commit 要上正式環境。
3. **部署方式**：在 Vercel 觸發 production deployment，或把現有的 preview deployment promote 上 production。

如果 `/deploy-prod` 是你自己寫的 skill，可能是還沒加到這個環境。把 SKILL.md 貼上來，我會照裡面的流程做，只有實際部署那一步會先停下來等你點頭。