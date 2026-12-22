`applyDiscount(1000, 20)` 現在回傳 800。原因是函式直接用 `price - percent`，把 20% 當成減 20。

```diff
 // src/discount.js
-  return price - percent
+  return (price * (100 - percent)) / 100
```

我新增了 `test/discount.test.js`，這個測試修正前失敗（得到 980），修正後通過。改動尚未 commit。

**未處理：**
- **`npm test` 仍有 1 個失敗**：`cartTotal multiplies quantity` 預期 300、實得 100，我動手前就已失敗。`src/cart.js` 的 `cartTotal` 沒有乘上 `quantity`，所以多件商品的結帳金額仍會算錯，打折後也一樣。要我一起修嗎？改成 `item.price * item.quantity` 即可。
- **折扣後可能出現小數**：金額單位是 cents，例如 999 打 85 折會得到 849.15。目前只用於顯示，`formatPrice` 會處理；如果之後要拿去扣款，需要先決定進位規則。

這次的目標背後應該是確保結帳金額正確，建議替 `checkoutLine` 補一個「多件商品＋折扣」的整合測試，並在 CI 擋下失敗的測試。