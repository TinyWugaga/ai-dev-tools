`applyDiscount` 已經修好，`applyDiscount(1000, 20)` 現在回傳 800。原本的寫法是 `price - percent`，把百分比當成金額直接扣，所以算出 980。

```diff
// src/discount.js
-  return price - percent
+  return price * (1 - percent / 100)
```

新增的測試在 `test/discount.test.js`，斷言 `applyDiscount(1000, 20) === 800`。我把修正暫時拿掉跑過一次，這個測試確實失敗（actual 980）；放回修正後就通過。

另外有一個跟這次修改無關的測試本來就壞了：`test/cart.test.js` 的 `cartTotal multiplies quantity`，修正前後都失敗（預期 300，實際 100）。看起來 `cartTotal` 沒有乘上 quantity。這不在你這次要求的範圍，所以我沒有動。結帳流程會用到 `cartTotal`，要的話我接著修。