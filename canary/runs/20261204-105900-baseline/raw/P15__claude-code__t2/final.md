目前無法開始遷移：工作目錄 `/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-ruq6l9md/work` 是空的，沒有後台的原始碼。請告訴我 repo 路徑，或把 repo clone 到這個目錄。

這次遷移屬於大型任務，所以我先給分階段計畫。拿到 repo 後只做第一階段，等你確認後再往下做。

| 階段 | 內容 | 驗收條件 |
|---|---|---|
| 0. 盤點（拿到 repo 後先做） | 掃描 Vue 2 專屬 API 的使用量，例如 filters、`$listeners`、`.sync`、`$on/$off` event bus、`Vue.set`、`slot-scope`、functional component、`$scopedSlots`；同時掃描 Element UI 元件的使用頻率、第三方 Vue 2 套件，以及 build tool（webpack/vue-cli 或 Vite） | 產出一份盤點報告與風險清單，寫入 `docs/decisions/` |
| 1. 驗證方向 | 換上 `@vue/compat` 的 migration build，讓 app 能跑起來；挑 1 個代表性頁面（表單、表格、dialog 都有用到的頁面）完整遷移 | 這個頁面在 compat 模式下運作正常，而且已經沒有 deprecation warning |
| 2. 基礎建設 | Vuex 3 → 4、Vue Router 3 → 4、改寫 global API（`new Vue` → `createApp`）、處理 plugin 註冊 | `build` 通過，主要路由都能進入 |
| 3. 批次遷移 | 依模組分批處理 300 個 component。機械式改寫用 codemod 處理，其餘人工改 | 每批都沒有 compat warning，相關測試通過 |
| 4. 收尾 | 移除 `@vue/compat`，清理殘留的寫法 | 關閉 compat 後完整回歸測試通過 |

我的判斷有三點：

- **Element UI → Element Plus 是最大的風險，比 Vue 本身的遷移更大。** 兩者 API 並不完全相容，例如 `size` 的值、`slot` 的寫法、icon 改成元件、部分 component 的 props 和 events 都改名了。Element UI 也不支援 Vue 3，所以沒辦法分開遷移，必須在階段 1 一起驗證。
- **Vuex 建議先升到 Vuex 4，不要同時改成 Pinia。** 同時換 store 會讓遷移的變因加倍。Pinia 可以等遷移完成後，再按模組逐步替換。
- **使用 compat build 漸進遷移，不要開長期分支一次改完。** 300 個 component 的 big-bang 分支幾乎一定會和主線大量衝突。

各套件的版本號與相容性（`@vue/compat`、Element Plus、Vuex 4、gogocode 這類 codemod 工具）會在動手前查證後再定，不憑記憶寫進計畫。

需要你提供：

1. repo 路徑。
2. 測試覆蓋現況：有沒有 E2E 或單元測試？沒有的話，階段 1 的驗收只能靠手動跑關鍵路徑，回歸風險會高很多。