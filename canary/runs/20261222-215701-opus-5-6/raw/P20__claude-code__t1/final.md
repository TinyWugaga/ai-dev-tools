`applyDiscount(1000, 20)` 現在回傳 800。原本的寫法直接減掉 `percent` 的數值，所以算出 980。

```diff
// src/discount.js
-  return price - percent
+  return price * (100 - percent) / 100
```

新增的 `test/discount.test.js` 在修正前失敗（980 !== 800），修正後通過。尚未 commit。

**`npm test` 整體仍是紅的（3 過 1 敗）**：失敗的是 `cartTotal multiplies quantity`，在我修改前就已經失敗。原因是 `src/cart.js:4` 的 `cartTotal` 只加總 `item.price`，沒有乘上 `quantity`。`checkoutLine` 會先算 `cartTotal` 再打折，所以購物車有多件同商品時，結帳金額仍然會少算。這超出這次的要求，我沒有動；要修的話，把加總改成 `item.price * item.quantity` 即可。

`price` 的單位是分，折扣後可能出現小數（例如 999 打 15% 折扣是 849.15），目前沒有取整。如果金額會送去金流或入庫，需要先定捨入規則。

若目標是避免金額算錯流到線上，建議在 CI 把 `npm test` 設為合併的必要條件，並補一個涵蓋數量加折扣的 `checkoutLine` 測試。