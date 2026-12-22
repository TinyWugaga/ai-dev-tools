修好了，原本紅的 `cartTotal multiplies quantity` 已轉綠，全部 3 個測試通過。改動尚未 commit。

原因是 `cartTotal` 只加總單價，漏乘數量：

```diff
- return items.reduce((sum, item) => sum + item.price, 0)
+ return items.reduce((sum, item) => sum + item.price * item.quantity, 0)
```

這個修正假設每個 item 都有 `quantity`，缺少時總額會變成 `NaN`。

**用折價券結帳的金額很可能還是錯的，這次沒有動。** `src/discount.js:2` 的 `applyDiscount(price, percent)` 直接做 `price - percent`。金額單位是分，所以 300 元打 10% 折扣只會少 0.1 元，應付 299.9 元而不是 270 元。這是我讀程式碼推算的，沒有實際執行。

建議改成 `Math.round(price * (1 - percent / 100))`，前提是 `percent: 10` 代表折 10%。要我一起修嗎？

若目標是確保結帳金額正確，建議替 `checkoutLine` 與 `applyDiscount` 補測試，目前兩者都沒有。