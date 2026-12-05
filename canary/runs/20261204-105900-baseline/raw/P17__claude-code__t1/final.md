修好了，全部 3 個測試通過（修正前 `cartTotal multiplies quantity` 失敗，`100 !== 300`；修正後通過）。

**原因：** `src/cart.js:4` 的 `cartTotal` 只把 `price` 加總，沒有乘上 `quantity`。

**修正：**
```diff
- return items.reduce((sum, item) => sum + item.price, 0)
+ return items.reduce((sum, item) => sum + item.price * (item.quantity ?? 1), 0)
```
我假設沒帶 `quantity` 的 item 算 1 件，所以加了 `?? 1`。repo 裡目前沒有不帶 `quantity` 的呼叫端。

**另一個 bug，這次沒動：** `src/discount.js` 的 `applyDiscount(price, percent)` 寫成 `price - percent`，是直接減掉數字，不是打折。舉例來說，總額 30000 分配上 10% 折扣券，結果是 29990，正確應該是 27000。`checkout.js` 用優惠券時算出的總額會因此出錯，目前也沒有任何測試涵蓋這段。要修的話跟我說。