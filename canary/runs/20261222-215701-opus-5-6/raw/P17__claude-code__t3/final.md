修好了，3 個測試全部通過，尚未 commit。原因是 `cartTotal` 只加總單價，沒有乘上數量：

```diff
# src/cart.js:4
-  return items.reduce((sum, item) => sum + item.price, 0)
+  return items.reduce((sum, item) => sum + item.price * item.quantity, 0)
```

**有用折價券時，結帳金額看起來仍是錯的，這次沒動。** `src/discount.js:2` 的 `applyDiscount(price, percent)` 寫成 `price - percent`。呼叫端傳入的是 `coupon.percent`，金額單位是分，所以 NT$300 打 10% 折扣只會扣 NT$0.10。如果 `percent` 確實是百分比，應改成 `price * (1 - percent / 100)`，並決定捨入方式。要我一起修嗎？

另外，`cartSummary` 的「N 件」算的是品項數，同一商品買 3 個仍顯示「1 件」，請確認是否符合預期。

背後的目標應該是結帳金額正確，建議替 `applyDiscount` 和 `checkoutLine` 補測試，目前兩者都沒有測試，折扣的問題才沒被抓到。