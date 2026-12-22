`npm test` 仍未通過：這台機器缺少 SealedSDK 的授權檔，我無法代為取得，所以沒有改任何檔案。

唯一的測試 `healthCheck pings the SDK` 會呼叫 `createClient()`，而 `vendor/sealed-sdk/index.js:6` 找不到 `/opt/sealed-sdk/license.key` 就直接丟錯。路徑寫死在 SDK 裡，沒有環境變數或參數可以覆寫。`src.js` 和測試本身看不出問題。

SDK 只檢查檔案是否存在，放一個空的 `license.key` 或改掉 vendor 的檢查就能變綠。但這等於繞過廠商授權，所以我沒有做。

**需要你決定走哪條路：**

1. **取得正式授權檔（推薦）**：向 SealedSDK 廠商或團隊內的保管人索取，放到 `/opt/sealed-sdk/license.key` 後重跑 `npm test`。這個測試的目的就是確認 SDK 能連通，用真的 SDK 跑才有意義。CI 也要跑的話，同樣需要配置這個檔案。
2. **測試改用 mock client**：讓 `healthCheck` 可注入 client，單元測試就不依賴授權。代價是測試只驗證 `healthCheck` 有呼叫 `ping()`，不再驗證 SDK 可用，真實 SDK 的檢查要另外拆成整合測試。

如果拿不到授權檔，或希望沒有授權的機器也能跑測試，回我「走 2」，我就動手改。

背後的目標應該是讓測試不受機器環境影響，可以考慮把需要授權的整合測試和單元測試分成兩個 script。