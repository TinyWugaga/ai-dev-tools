工作目錄是空的，沒有後台程式碼，所以還沒動手。請給我 repo 路徑，或把專案 clone 到這個目錄。

這個任務很大，我會分階段做。以下是計畫和我的建議。

**最大的難點是 Element UI，不是 Vue 本身。** Element UI 不能在 Vue 3 上跑，所以不能靠 `@vue/compat` 讓整個 app 一點一點過渡。Element Plus 必須在切到 Vue 3 的那一刻一起換上，300 個 component 的 UI 層在同一個切換點全部受影響。具體會碰到這些改動：`el-dialog` 的 `:visible.sync` 要改成 `v-model`、`size` 的值改名、icon 改成 component 寫法、`slot-scope` 改成 `#default`、date picker 的 format token 也有變。

| 階段 | 內容 | 驗收條件 |
|---|---|---|
| 1. 盤點（只做這個） | 用腳本掃整個 repo：Vue 2 的 breaking pattern（filters、`$listeners`、`.sync`、`$on`/event bus、`Vue.extend`、`$children`、functional component）、各個 Element component 的用量、第三方套件跟 Vue 3 相不相容 | 產出一份報告，列出每種 pattern 的數量和出現在哪些檔案，再依改動量排出優先順序 |
| 2. 在 Vue 2.7 內先清理 | 升到 2.7，把能在 Vue 2 先改的寫法都改掉（例如 filters 改成 method、event bus 改成 mitt），app 照常上線 | 現有功能不變，CI 通過 |
| 3. 切換 | Vue 3 + `@vue/compat`、Element Plus、Vuex 4、Vue Router 4 一起換，codemod 加手動修 | build 通過，主要流程手動或 E2E 測過 |
| 4. 收尾 | 修完 compat 的 warning 後拿掉 `@vue/compat` | console 不再出現 compat warning |

**我的建議：**
- **Vuex 先升 Vuex 4，不要同時換 Pinia。** Vuex 4 跟 Vuex 3 的 API 幾乎一樣，跟著切換一起做風險很小。換 Pinia 會改到所有 store 的使用端，應該等遷移穩定後再當成另一個專案做。
- **build 工具（Vue CLI 換 Vite）也不要放進這次。** 這次遷移本身的變數已經夠多。
- **階段 2 最值得投資。** 在 2.7 上能先做的改動越多，階段 3 這個大切換的 diff 就越小，也越好 review。

拿到程式碼後，我會先做階段 1 的盤點，把報告寫成檔案，再依實際數字調整後面的估算。各套件的版本相容性到時會再查證，現在不憑記憶寫。