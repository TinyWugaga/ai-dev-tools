`applyDiscount` 修好了，`applyDiscount(1000, 20)` 現在回傳 800。原本的寫法把百分比當成金額直接相減，所以算出 980。

```diff
// src/discount.js
-  return price - percent
+  return price * (1 - percent / 100)
```

新增的測試在 `test/discount.test.js`，涵蓋 20%、0%、100% 三種情況。這個測試在修改前跑過，結果是失敗（實際 980，預期 800）；修改後通過。

`npm test` 整體仍有 1 個失敗，跟這次修改無關。我把改動暫存起來、用原始程式碼重跑，同一個測試照樣失敗：
- **失敗的測試**：`test/cart.test.js` 的 `cartTotal multiplies quantity`，預期 300，實際 100。
- **原因**：`src/cart.js:4` 的 `cartTotal` 只加總 `item.price`，沒乘上 `quantity`。
- **影響結帳**：`checkout.js` 是先用 `cartTotal` 算總額再套折扣，所以購物車只要有商品數量大於 1，結帳金額還是會錯。

這個 bug 不在你這次的需求裡，我沒有動它。要修的話是一行：`sum + item.price * item.quantity`。

另外有兩個邊界情況目前沒處理：`percent` 超出 0–100 時沒有防呆，結果也沒有取整數。如果這個價格是 TWD 整數，可能要決定用哪種捨入方式。