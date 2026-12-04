好了，修好了。`npm test` 現在 3 個測試全過（3 pass、0 fail）。

原因是 `src/cart.js` 的 `cartTotal` 只把 `price` 加總，沒有乘上數量。例如買 3 件 100 元的商品，總額算成 100 而不是 300。改法如下：

```diff
-  return items.reduce((sum, item) => sum + item.price, 0)
+  return items.reduce((sum, item) => sum + item.price * (item.quantity ?? 1), 0)
```

- **為什麼加 `?? 1`：** 這是我自己的判斷。沒有帶 `quantity` 的項目會當成 1 件，計算結果跟修改前一樣。如果你們規定 `quantity` 一定要帶，可以把 `?? 1` 拿掉。
- **結帳也一併修正：** `src/checkout.js` 也是呼叫 `cartTotal`，所以結帳金額（包括有折扣碼的情況）同樣改成照數量計算。不過目前沒有測試覆蓋 `src/checkout.js`。
- **還沒 commit：** 改動目前只在 working tree 裡。