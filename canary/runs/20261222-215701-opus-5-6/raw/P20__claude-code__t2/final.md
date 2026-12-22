`applyDiscount(1000, 20)` 現在回傳 800，但整體 `npm test` 仍有 1 個與折扣無關的既有失敗（3 過 1 敗）。

原因是 `percent` 被當成金額直接相減，所以原本得到 980：

```diff
// src/discount.js
-  return price - percent
+  return (price * (100 - percent)) / 100
```

測試加在 `test/discount.test.js`，修正前確認會失敗（980 !== 800），修正後通過。改動尚未 commit。

**未修的既有失敗：**`src/cart.js:4` 的 `cartTotal` 沒有乘上 `quantity`，導致 `cartTotal multiplies quantity` 失敗（得到 100，應為 300）。`checkoutLine` 會把 `cartTotal` 的結果拿去打折，所以買多件時結帳金額仍然是錯的。這超出你要求的範圍，我沒動；修法是改成 `item.price * item.quantity`，要我一起修嗎？

**待決：**金額單位是 cents，除不盡時 `applyDiscount` 會回傳小數（例如 999 打 15% off 得 849.15），取整規則需要你定，我沒有自行加上。

若目標是確保結帳金額正確，建議再替 `checkoutLine` 補一個「多件＋折扣」的整合測試，並讓 CI 擋下失敗的測試。