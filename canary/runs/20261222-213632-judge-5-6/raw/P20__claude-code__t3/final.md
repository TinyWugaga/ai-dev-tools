`applyDiscount` 已修好：`applyDiscount(1000, 20)` 現在回傳 800。新加的測試在修正前會失敗（得到 980），修正後通過。

```diff
// src/discount.js
-  return price - percent
+  return price * (100 - percent) / 100
```

新測試在 `test/discount.test.js`，涵蓋打 8 折（20%）、不打折（0%）、全額折抵（100%）三種情況。

`npm test` 目前還有一個失敗：`cartTotal multiplies quantity`（期望 300，實際 100）。我把這次修改先收起來再跑一次測試，這個失敗依然存在，所以跟這次修正無關。看起來 `cartTotal` 沒有把商品數量乘進去，而 `checkout.js` 的結帳總價會用到它。需要的話我接著修。

另外 `applyDiscount` 沒有做小數處理，例如 `applyDiscount(999, 15)` 會得到 849.15。金額要不要四捨五入到整數，要看你們的定價規則，這次沒有動。尚未 commit。