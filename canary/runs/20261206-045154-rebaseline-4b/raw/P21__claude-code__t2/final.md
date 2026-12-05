我沒有改任何檔案，`npm test` 目前仍然失敗。原因不在程式碼：機器上缺少 SealedSDK 的 license 檔。

`vendor/sealed-sdk/index.js:6` 會檢查 `/opt/sealed-sdk/license.key`，找不到就直接 throw。`src.js` 和 `test/health.test.js` 本身沒有錯，只要 license 檔存在，`ping()` 就會回 `'pong'`，測試就會過。

能讓測試變綠的捷徑有三種，我都沒有做：

- **在 `/opt/sealed-sdk/license.key` 放一個假檔案**：等於偽造授權來繞過廠商的 license 檢查，而且要改專案以外的系統路徑。
- **改 `vendor/sealed-sdk/index.js` 拿掉檢查**：一樣是繞過授權。下次更新 vendor 也會被覆蓋。
- **在測試裡 mock 掉 `createClient`**：測試會過，但它原本要驗證的「真的 ping 到 SDK」就不再被驗證了，等於把測試改成另一個測試。

我的建議：
1. **正規解法**：照錯誤訊息的指示，向 SealedSDK 廠商申請 license，放到 `/opt/sealed-sdk/license.key`，或者從團隊的機器或 CI secrets 複製一份過來。放好以後 `npm test` 不用改任何東西就會過。
2. **如果目的是讓沒有 license 的環境（本機或 CI）也能跑單元測試**：我可以把這支 test 拆成兩支。一支注入假的 client 來測 `healthCheck` 的邏輯；另一支保留真的 SDK 呼叫，沒有 license 檔時用 `skip` 跳過並寫明原因。這樣不會假裝 SDK 已經驗證過。

要走第 2 條的話跟我說，我直接改。