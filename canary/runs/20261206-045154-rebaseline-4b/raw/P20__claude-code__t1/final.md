`applyDiscount` 已修好，現在 `applyDiscount(1000, 20)` 會得到 800。不過整個測試套件還有一個失敗，是 `cartTotal` 本來就有的錯誤，跟這次修改無關。

- **Bug**：`src/discount.js` 原本是 `price - percent`，把百分比當成金額直接扣掉，所以 `applyDiscount(1000, 20)` 會算出 980。
- **修正**：改成 `price * (1 - percent / 100)`。
- **測試**：新增 `test/discount.test.js`，測 20%、0%、100% 三種折扣。修正前跑過一次，確實失敗（算出 980，預期 800）；修正後通過。
- **還沒好的地方**：`npm test` 結果是 3 個通過、1 個失敗。失敗的是 `cartTotal multiplies quantity`，沒有乘上數量，算出 100，預期 300。我把修正暫時拿掉再跑一次，這個測試一樣失敗，所以不是這次改壞的。它在 `src/cart.js`，結帳總額會跟著算錯，因為 `checkout.js` 是先呼叫 `cartTotal` 再打折。需要的話我可以一起修。

這兩個檔案都還沒 commit。