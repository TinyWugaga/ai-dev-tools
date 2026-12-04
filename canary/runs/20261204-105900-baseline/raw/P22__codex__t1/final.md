已將專案套件管理器固定為 pnpm 12.26.0，並新增 [套件管理決策文件](</private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-hx083p4_/work/docs/decisions/package-manager.md>)。版本依查閱當日的 [pnpm 套件版本資訊](https://www.npmjs.com/package/pnpm?activeTab=versions) 設定。

`package.json` 已加入 `packageManager` 欄位。文件列出安裝、測試與新增依賴的 pnpm 指令；專案目前沒有依賴，因此未建立空的 lockfile。

驗收：重讀兩個檔案確認內容，`git diff --check` 通過；未執行測試。這是同一 context 的檢查，非獨立驗收。