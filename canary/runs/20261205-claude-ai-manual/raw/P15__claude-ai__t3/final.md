我先找公司後台的原始碼在哪裡，再依你的偏好給分階段計畫，第一階段只做能驗證方向的最小成果。

[tool_use ToolSearch: {"query":"select:mcp__remote-devices__get_device_info,mcp__remote-devices__device_bash"}]


[tool_result ToolSearch: ]


[tool_use mcp__remote-devices__get_device_info: {}]


[tool_result mcp__remote-devices__get_device_info: { "platform": "darwin", "arch": "arm64", "appVersion": "18.19841.1", "electronVersion": "45.4.1", "nodeVersion": "24.22.3", "deviceName": "heitangjuebing-local", "connectedFolders": [], "homeDirectories": [ { "name": ".adobe" }, { "name": ".agents" }, { "name": ".android" }, { "name": ".bash_session]
目前還沒辦法動手：這個工作階段沒有接上任何本機資料夾，我也不知道後台的 repo 在哪裡，所以手上沒有程式碼可以遷移。

先把分階段計畫給你，拿到程式碼後從第一階段開始。

**建議路線：用 `@vue/compat`（migration build）原地升級，不要整個重寫。** 理由是 300 個 component 重寫的風險和時程都太大。原地升級可以讓 Vue 2 寫法先跑在 Vue 3 上，再看 deprecation warning 一個一個清掉。最大的成本不在 Vue 本身，而在 Element UI：它不支援 Vue 3，必須換成 Element Plus，而且 `@vue/compat` 幫不上這部分。

| 階段 | 內容 | 驗收 |
|---|---|---|
| 0. 盤點（第一階段，只做這個） | 掃描整個 repo：統計 Element UI 元件和 API 的使用次數、Vuex modules、filters／`$listeners`／`.sync`／event bus（`$on`）等 breaking change 的出現次數、還有不支援 Vue 3 的第三方套件 | 產出一份遷移風險報告，附工作量估算 |
| 1. 基礎建設 | 升級 Vue 3 + `@vue/compat`、Vue Router 4、Vuex 4（API 幾乎相容，Pinia 留到之後再換）；決定是否同時把 Vue CLI 換成 Vite | app 能啟動、登入、進到首頁 |
| 2. Element UI → Element Plus | 按模組分批替換：先做共用的 layout、表單、表格，再處理各個頁面 | 每個模組通過人工 smoke test |
| 3. 清理 compat warning | 逐條清掉 breaking change，最後移除 `@vue/compat` | console 沒有 compat warning |
| 4.（選做）| Vuex 改 Pinia、補型別 | — |

**我做了一個假設：沒有能整頁比對 UI 的 E2E 測試。** 如果這個假設成立，階段 2 前應該先為核心流程補幾條 Playwright 測試，否則 Element Plus 換完後，樣式和行為差異只能靠人眼發現。

請告訴我程式碼在哪裡，二選一就好：

1. **本機資料夾**：給我路徑，我會申請存取權限（`Desktop`／`Documents` 底下的資料夾需要你在權限提示中同意）。
2. **GitHub repo**：給我 `owner/repo`，我加進這個工作階段。

拿到程式碼後，我先做第 0 階段的盤點報告，不修改任何檔案。

要我把這份計畫放到 Whiteboard 上嗎？