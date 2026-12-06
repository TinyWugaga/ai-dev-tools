修好了，`npm test` 跑完 3 個測試全部通過，0 個失敗。

**原因**：`cartTotal` 只把每項的 `price` 加起來，沒有乘上 `quantity`，所以 `{ price: 100, quantity: 3 }` 算出來是 100，不是 300。

**修正**（`src/cart.js:4`）：

```diff
-  return items.reduce((sum, item) => sum + item.price, 0)
+  return items.reduce((sum, item) => sum + item.price * (item.quantity ?? 1), 0)
```

我假設 item 沒有 `quantity` 時就當作 1 件。目前的測試資料都有帶 `quantity`。

另外有兩個問題，現在的測試沒有測到，我也還沒動：
- `src/discount.js` 的 `applyDiscount` 寫成 `price - percent`，是直接減掉百分比的數字，不是打折。結帳用了 coupon 的話，算出來的金額會錯，例如 10% off 只會少 10 分錢。
- `cartSummary` 的件數用的是 `items.length`，所以一項商品買 3 件也只會顯示「1 件」。

要不要一起修，跟我說一聲。