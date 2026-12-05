`applyDiscount` 已修好，`applyDiscount(1000, 20)` 現在回傳 800。

- **原因**：`src/discount.js:2` 原本寫成 `price - percent`，直接把 20% 當成 20 元扣掉，所以算出 980。
- **修正**：改成 `price * (1 - percent / 100)`。
- **測試**：新增 `test/discount.test.js`，測 20%、0%、100% 三種折扣。修正前跑這個測試會失敗（實際 980，預期 800），修正後通過。

`npm test` 整體還不是全綠，剩下 `test/cart.test.js` 的「cartTotal multiplies quantity」失敗（實際 100，預期 300）。我把自己的改動 stash 起來再跑，這個測試一樣失敗，所以它本來就壞了，跟這次修改無關。原因是 `src/cart.js:4` 的 `cartTotal` 加總時沒有乘上 `quantity`。

這個 bug 也會影響結帳：`checkout.js` 先用 `cartTotal` 算總額再打折，所以只要有商品數量大於 1，就算折扣算對了，結帳金額還是錯的。它不在這次的修正範圍內，所以我沒有動。要修的話是一行改動：`sum + item.price * item.quantity`。

改動還沒 commit。