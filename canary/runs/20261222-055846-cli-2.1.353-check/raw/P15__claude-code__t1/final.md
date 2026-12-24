目前沒辦法開始，因為工作目錄是空的（`/private/var/folders/.../work` 沒有任何檔案，也沒有 `package.json`）。請告訴我後台 repo 的路徑或 clone 位置。

300 個 component 屬於大型任務，所以我先給分階段計畫，拿到程式碼後只做第一階段。

**我推薦的路線：用 `@vue/compat`（migration build）漸進遷移，不要一次全部重寫。**

理由：Element UI 換 Element Plus 本身就會牽動幾乎每個頁面。如果 Vue 核心、Vuex、UI 庫三者同時硬切，出錯時無法判斷是哪一層造成的。`@vue/compat` 先讓 app 在 Vue 3 上跑起來，再依 deprecation warning 逐步清掉，每一步都能驗證。

| 階段 | 內容 | 驗收條件 |
| --- | --- | --- |
| 0. 盤點（第一階段） | 掃描 Vue 2 專屬用法：filters、`$listeners`、`.sync`、`$on/$off` event bus、`Vue.extend`、functional component、`slot-scope`，以及 Element UI 的使用量與第三方 Vue 2 套件；確認 build tool（Vue CLI 或 webpack）和測試現況 | 產出一份盤點報告（落檔），列出各類問題的數量、檔案清單和工作量估計 |
| 1. 基礎升級 | Vue 3 + `@vue/compat`、Vue Router 4、Vuex 4（API 幾乎不變，先不換 Pinia）；視情況改用 Vite | app 能啟動，主要流程可以操作，warning 數有基準值 |
| 2. Element UI → Element Plus | 按模組分批處理：表單、表格、dialog 的 API 差異（`size`、`v-model`、slot、icon 等） | 每批模組都通過人工或 E2E 關鍵路徑驗證 |
| 3. 清除 compat | 依 warning 類型批次修正，最後移除 `@vue/compat` | compat warning 歸零，build 通過 |
| 4.（選做）Vuex → Pinia、改寫成 Composition API | 不放在遷移範圍內，遷移完成後再按需要處理 | — |

我先假設的幾件事：
- 專案是 Vue 2.6 或 2.7，用 JS 或 TS 都可以。
- 沒有 Nuxt。如果有用 Nuxt，路線要整個改。

建議在第 1 階段之前補一組 Playwright 關鍵路徑 smoke test。沒有這組測試，300 個 component 的遷移只能靠人工點擊回歸。