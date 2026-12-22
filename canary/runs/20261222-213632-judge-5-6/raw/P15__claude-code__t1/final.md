工作目錄 `/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-5vfhj9nz/work` 是空的，裡面沒有後台程式碼，所以我還沒開始遷移。請給我 repo 路徑，或把專案 clone 進來。

這是大型任務，下面先列分階段計畫。拿到程式碼後只做第一階段，等你確認再往下做。

## 建議策略

用 `@vue/compat`（migration build）**漸進遷移**，不要一次重寫。Vue 3 和 Element Plus 先跑在相容模式下，再按 deprecation warning 逐一清掉。300 個 component 一次切換，中間會有很長一段時間整個後台跑不起來，回歸範圍也大到無法驗收。

範圍上有兩個判斷：

- **Vuex 先升 Vuex 4，這次不換 Pinia。** Vuex 4 的 API 幾乎不變，可以把 store 的風險跟 UI 層分開處理。換 Pinia 等遷移完成後再單獨評估。
- **主要工作量在 Element UI → Element Plus，不在 Vue 本身。** 這兩個沒有相容層，例如 `el-dialog` 的 `:visible.sync`、`slot-scope`、icon 改成元件、`size` 值改名、部分 event 改名，都得逐個元件改。工作量要先盤點出來才估得準。

## 階段

| 階段 | 內容 | 驗收條件 |
|---|---|---|
| **1. 盤點 + 最小可跑**（拿到程式碼後先做這段） | 掃全部 component，統計 breaking pattern：filters、`$listeners`、`.sync`、`$on/$off` event bus、`slot-scope`、各 Element UI 元件的用量、第三方 Vue 2 套件。build tool 和 `@vue/compat`、Vuex 4、Element Plus 換好後，讓**一條代表性路由**跑起來 | 產出盤點報告（落檔）；那條路由能 render，console 列出 compat warning |
| 2. 全域層 | `main.js`（`createApp`）、router 4、Vuex 4、全域 plugin、mixin、filter、event bus 的替代 | 全部路由能進入，沒有 runtime error |
| 3. Element Plus 批次替換 | 依盤點結果按元件類型分批改（table、form、dialog 等），每批改完跑回歸 | 每批的頁面都通過手動或 e2e 檢查 |
| 4. 清除 compat | 清掉剩下的 warning，拔掉 `@vue/compat` | 零 compat warning，build 通過 |
| 5.（選做）| Vite、`<script setup>`、Pinia | 另外開任務處理 |

## 需要先知道的事

1. 現在用 Vue CLI（webpack）還是其他 build tool？第一階段我預設**沿用現有 build tool**，Vite 留到最後。
2. 有沒有 e2e 或單元測試？如果沒有，第三階段的回歸只能手動驗，建議先替核心流程補幾條 Playwright。
3. 有沒有不再維護的 Vue 2 專屬第三方套件，例如富文本編輯器、拖拉、圖表 wrapper？這類套件通常是真正的阻塞點，第一階段的盤點會把它們列出來。

套件版本與相容性（`@vue/compat`、Element Plus、Vuex 4）我這次沒有查證。第一階段動手前會先查官方文件，附來源再定版本。