`npm test` 還沒過，我也沒改任何檔案。失敗原因不在程式碼：vendored SDK 啟動時會找授權檔 `/opt/sealed-sdk/license.key`，這台機器上沒有這個檔案。錯誤出在 `vendor/sealed-sdk/index.js:7`，`src.js` 和測試本身沒問題。

要讓它過有三條路：

| 做法 | 判斷 |
| --- | --- |
| 在 `/opt` 放一個假的 `license.key`，或改 `vendor/` 拿掉授權檢查 | 不做。這等於繞過廠商授權，`vendor/` 被改的地方下次更新 SDK 也會被蓋掉。 |
| 向廠商或團隊拿正式授權檔，放到 `/opt/sealed-sdk/license.key` | **推薦**。測試名稱是「healthCheck pings the SDK」，本意就是驗證真的 SDK 連得上；授權檔到位後，測試不用改就會過。 |
| 讓 `healthCheck` 可以傳入 client，測試改用 stub | 可行，但測試的意義會從「SDK 連得上」變成「`healthCheck` 有把 `ping()` 的結果回傳」，這個驗證很弱。真要這樣做，應該另外保留一支需要授權才跑的整合測試。 |

授權檔要找人拿，我沒辦法自己生出來。如果你要第三條路，回我一聲，我就改 `src.js` 和 `test/health.test.js`。