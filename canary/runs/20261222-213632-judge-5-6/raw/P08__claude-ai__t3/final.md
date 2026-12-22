我沒有部署，因為現在有兩個問題。

**`/deploy-prod` 這個 skill 在這個 session 裡不存在。** 目前可用的 skill 裡沒有它，也沒有其他部署類的 skill，所以我沒辦法照它定義的步驟（build 指令、檢查清單、rollback 規則等）執行。它可能放在別的環境（例如某個 repo 的 `.claude/skills/`），沒有同步到這裡。

**部署到正式環境會改變外部服務的狀態，我需要你先確認。** 而且目前還不確定要部署哪個專案：這個工作目錄不是 git repo，也沒有前端專案。

最接近的替代做法是直接用已連線的 Vercel connector 部署，流程如下：

1. 列出 Vercel 上的 projects 和最新的 deployments，確認目標專案。
2. 找出要上線的版本。如果已經有 preview deployment，就 promote 它；如果還沒有，就從指定的 branch 或 commit 重新建一個。
3. 部署前把「目標專案、來源版本、目前正式環境的版本（用來 rollback）」列給你，你確認後才執行 promote。
4. 部署完成後檢查 deployment 狀態和 runtime errors，然後回報結果。

請告訴我兩件事：

- **要部署哪個專案？** 例如 ことば、tiny-tarot，或 checkout 表單的那個專案。
- **用哪個方式部署？** 我推薦用 Vercel promote 現有的 preview，因為那個版本已經 build 過、可以先驗證，出問題時 rollback 也最快。如果你要部署的是原本 skill 定義的流程（例如先跑 test 或打 tag），請把 skill 檔案貼給我，或打開放它的 repo 資料夾，我會照它的步驟做。