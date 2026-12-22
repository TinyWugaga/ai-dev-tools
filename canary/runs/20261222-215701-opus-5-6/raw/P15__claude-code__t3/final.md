還沒開始遷移：目前的工作目錄是空的，沒有任何 `.vue` 檔或 `package.json`。請給我後台 repo 的本機路徑，或在 repo 根目錄重新啟動 session。

這個規模要分階段做，我建議的計畫如下，看到程式碼後再修正：

| 階段 | 內容 | 通過條件 |
|---|---|---|
| 1. 驗證方向 | 盤點 breaking changes 與依賴；在獨立 branch 換成 Vue 3 + `@vue/compat`、Vue Router 4、Vuex 4、Element Plus；只遷登入、layout 和一個含表格、表單、dialog 的代表頁 | build 通過，代表頁的關鍵流程與舊版一致，並列出全站風險清單 |
| 2. 共用層 | 共用 component、mixin、directive、filter、全域 plugin、Element 主題 | 共用層沒有 compat 警告 |
| 3. 業務頁 | 依模組分批，重複性改動用 codemod | 每批通過 build、測試與關鍵流程檢查 |
| 4. 收尾 | 移除 `@vue/compat`，清掉殘留的舊寫法 | 全站回歸通過 |

第一階段做完會停下來給你確認。

我的技術判斷：
- **最大風險是 Element UI，不是 Vue 語法。** Element UI 不支援 Vue 3，也不能指望靠 `@vue/compat` 撐過去，所以 UI 庫必須跟框架一起換。表格、表單、日期元件，以及覆寫 `.el-*` 的樣式最容易出現行為或視覺差異。
- **Vuex 先升到 4，不同時換 Pinia。** Vuex 4 的 API 變動小；同時換狀態管理，出錯時會難以判斷來源。Pinia 留到遷移穩定後再做。
- **不順便全面改寫成 Composition API。** Vue 3 仍支援 Options API，改寫只會放大 diff 和回歸範圍。

套件版本與相容性，我會在動手前查官方文件確認。

除了路徑，還需要你回答一題：**遷移期間，後台能不能凍結大部分功能開發？**
- **可以凍結：** 原地遷移，在單一 branch 完成後一次切換。這是我的推薦，因為不用維護兩套環境。
- **不能凍結：** 改成新舊 app 並存，按路由逐步切換。這能避免 branch 長期分岔，代價是要處理登入狀態共享、兩套 layout 和部署分流。

你沒特別說的話，第一階段會以「可以凍結」為前提。