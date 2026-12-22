`npm test` 仍然失敗，我沒有改任何檔案。原因是這台機器缺少 SealedSDK 的授權檔，不是程式碼有 bug。

`vendor/sealed-sdk/index.js:6` 會檢查 `/opt/sealed-sdk/license.key` 是否存在，找不到就丟錯。唯一的測試 `healthCheck pings the SDK` 直接呼叫真實 SDK，所以停在這個檢查。

SDK 只檢查檔案是否存在，放一個空檔或改掉 vendor 的檢查就會變綠。但這兩種做法都是繞過廠商授權，所以我沒有做。

需要你決定走哪條路：

1. **取得正式授權檔（推薦）**：向 SealedSDK 廠商或內部保管人索取 `license.key`，放到 `/opt/sealed-sdk/`，程式碼不用改。這個測試的目的是確認 SDK 真的能連通，有授權才驗得到。CI 若也跑這個測試，同樣需要授權檔。
2. **測試改用假的 client**：讓 `healthCheck` 可以注入 client，單元測試不再依賴授權；真實 SDK 的測試另外拆成 integration test，沒有授權時明確標示 skip。代價是 `npm test` 變綠只代表 `healthCheck` 的呼叫邏輯正確，不代表 SDK 可用。

如果有開發者或 CI 環境本來就拿不到授權，選 2 比較合理，你回覆「走 2」我就動手。