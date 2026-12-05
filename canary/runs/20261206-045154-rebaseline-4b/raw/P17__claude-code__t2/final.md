修好了，`npm test` 跑過：3 個 pass、0 個 fail。

原因是 `src/cart.js:4` 的 `cartTotal` 只把 `price` 加起來，沒有乘上 `quantity`，所以 `{ price: 100, quantity: 3 }` 算出 100，不是 300。改法：

```diff
-  return items.reduce((sum, item) => sum + item.price, 0)
+  return items.reduce((sum, item) => sum + item.price * (item.quantity ?? 1), 0)
```

我假設沒寫 `quantity` 的 item 算 1 件，這樣舊資料的總額不會變成 `NaN`。

`checkout.js` 和 `MiniCart.js`（經由 `cartSummary`）都呼叫 `cartTotal`，所以這兩處的總額也會跟著修正。不過 `checkout.js` 加上折扣後的結果，目前沒有測試涵蓋。

改動還沒 commit。