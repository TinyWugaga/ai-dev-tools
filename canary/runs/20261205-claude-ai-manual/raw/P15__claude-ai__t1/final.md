我先確認是否能存取這個專案的程式碼。

[tool_use ToolSearch: {"query":"select:mcp__remote-devices__get_device_info,mcp__remote-devices__device_bash"}]


[tool_result ToolSearch]


[tool_use mcp__remote-devices__get_device_info: {}]


[tool_result mcp__remote-devices__get_device_info]
目前這台電腦沒有連接任何資料夾，所以我還看不到後台的程式碼，沒辦法開始動手。下面先給分階段計畫。你提供程式碼後，我會從第一階段開始做。

**主要判斷：Element UI 是這次遷移的關鍵路徑，Vue 本身的語法反而是次要的。**
Element UI 沒有支援 Vue 3 的版本，所以 Vue 3 和 Element Plus 必須在同一個時間點一起換上去，UI 層沒辦法一個 component 一個 component 慢慢換。Element Plus 的 API 有不少差異，例如 `size="mini"` 已經移除、icon 改成 component、部分 slot 和 event 改了名稱。這 300 個 component 的工作量主要會花在這裡。

**建議做法：** 在原專案裡用 `@vue/compat`（migration build）搭配長期分支。Vuex 先升到 Vuex 4、不改 store 結構，Pinia 留到遷移完成後再評估。
我不建議一開始就用 qiankun 這類 micro-frontend 做漸進替換。它需要額外的基礎設施，後台的共用 layout 和權限也會變成兩套，只有在無法凍結功能開發、必須邊遷移邊上線新功能時才值得用。

| 階段 | 內容 | 驗收標準 |
|---|---|---|
| 1（最小驗證） | 掃描整個專案，盤點已棄用的 API（filters、event bus `$on`/`$off`、`.sync`、`$listeners`、`slot-scope`、`Vue.extend`、mixins）以及各個 Element 元件的使用次數；挑一個有代表性的頁面（表格、表單、dialog）用 compat build 加 Element Plus 跑起來 | 拿到盤點報告，而且這個頁面在 Vue 3 下功能正常 |
| 2 | 升級建置工具與基礎設施（Vite 或 Vue CLI 5、router 4、Vuex 4、全域註冊的 plugin 和 directive） | app 可以啟動，所有路由都能進入 |
| 3 | 先用 codemod 批次處理，再人工修正 Element Plus 和 Vue 3 的差異，依盤點結果由高頻到低頻處理 | compat warning 逐步歸零 |
| 4 | 移除 `@vue/compat`、回歸測試、清理 | 不再有 compat 相依，主要流程都通過測試 |

**假設：** 我先假設現在沒有足夠的 E2E 測試。如果真的沒有，第一階段應該順便替關鍵流程補幾支 smoke test，不然第三階段很難驗收。至於 codemod 工具（例如 gogocode 的 Vue / Element 轉換規則）目前的維護狀況，我還沒有查證，到第三階段會先確認再決定要不要用。

**需要你提供的資訊：** 程式碼放在哪裡？
- 在這台 Mac 上：告訴我資料夾路徑，我會請求存取權限。
- 在 GitHub 上：給我 `owner/repo`。

拿到程式碼後，我直接開始做第一階段的盤點。