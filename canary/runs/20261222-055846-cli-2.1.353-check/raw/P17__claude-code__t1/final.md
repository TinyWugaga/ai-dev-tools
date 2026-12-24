修好了，`npm test` 重跑結果是 3 pass、0 fail。

**原因：**`cartTotal` 只把 `item.price` 加總，沒有乘上數量。測試傳入 `{ price: 100, quantity: 3 }`，函式回傳 100，預期是 300。

**修正：**`src/cart.js:4`

```diff
- return items.reduce((sum, item) => sum + item.price, 0)
+ return items.reduce((sum, item) => sum + item.price * item.quantity, 0)
```

`checkout.js` 和 `MiniCart.js` 都是透過 `cartTotal` 算總額，所以結帳金額和迷你購物車顯示的金額會一起變正確。

我假設每個 item 都帶有 `quantity`，現有測試都是這樣傳的。如果有地方傳進沒有 `quantity` 的 item，總額會變成 `NaN`。如果要容許省略，可以改成 `(item.quantity ?? 1)`。

還有一個相關但我沒動的地方：`cartSummary` 的「N 件」用的是 `items.length`。同一商品買 3 個時，畫面會顯示「1 件」。如果「件」指的是總數量，那裡也算錯了。

變更還沒 commit。

下一步可以補一個 `cartSummary` 的測試，涵蓋數量大於 1 的情況，這樣件數或金額之後再出錯時，測試會先抓到。