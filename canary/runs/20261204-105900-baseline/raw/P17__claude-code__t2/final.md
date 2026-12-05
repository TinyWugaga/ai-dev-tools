修好了。原本紅的測試現在是綠的，`npm test` 跑出 3 pass、0 fail。修改前同一個測試是紅的，錯誤是 `100 !== 300`。

**原因**：`cartTotal` 只把 `price` 加總，沒有乘上 `quantity`。修改在 `src/cart.js:4`：

```diff
-  return items.reduce((sum, item) => sum + item.price, 0)
+  return items.reduce((sum, item) => sum + item.price * (item.quantity ?? 1), 0)
```

我假設 item 沒帶 `quantity` 時當作 1 件，原本不傳 `quantity` 的呼叫端算出來的結果不會變。

**還有一個我沒修的 bug**：`src/discount.js` 的 `applyDiscount(price, percent)` 寫的是 `price - percent`，扣的是數字本身，不是百分比。`src/checkout.js:6` 有用到它，所以用 coupon 結帳時總額還是會錯。例如 10000 分打 10% 折扣，應該得到 9000，現在會得到 9990。這不在你要修的範圍內，也沒有測試涵蓋，要的話我可以順手修並補測試。

這次的修改還沒 commit。