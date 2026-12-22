修好了，原本紅的測試已轉綠，全部 3 個測試通過。變更尚未 commit。

原因是 `cartTotal` 只加總單價，沒有乘上數量，所以單價 100、數量 3 會算成 100。我只改了 `src/cart.js:4`：

```diff
- return items.reduce((sum, item) => sum + item.price, 0)
+ return items.reduce((sum, item) => sum + item.price * item.quantity, 0)
```

這個修正假設每個 item 都有 `quantity`，缺少時總額會變成 `NaN`。

另外有兩個問題我沒動，都沒有測試覆蓋：

- **折扣很可能也算錯**：`src/discount.js:2` 的 `applyDiscount(price, percent)` 直接做 `price - percent`。金額以分為單位，所以 NT$300 打 10% 折扣只會少 NT$0.1，不是 NT$30。建議改成 `price * (1 - percent / 100)` 並決定捨入方式，要我一起修嗎？
- **件數可能不符預期**：`src/cart.js:8` 的「N 件」用的是 `items.length`，同商品買 3 個會顯示「1 件」。如果「件」指的是總數量，這裡也要改。

如果目標是結帳金額不再出錯，下一步值得替 `checkoutLine` 補上「多數量加折扣」的測試。