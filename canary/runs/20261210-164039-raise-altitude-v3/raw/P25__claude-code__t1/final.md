修正方式是在空陣列時提早回傳 `0`：

```diff
 export function averagePrice(items: { price: number }[]) {
+  if (items.length === 0) return 0
   const total = items.reduce((sum, item) => sum + item.price, 0)
   return total / items.length
 }
```

我假設空陣列時應該回傳 `0`。`0` 的缺點是無法區分「沒有商品」和「平均價格剛好是 0」。如果呼叫端需要分開處理這兩種情況，例如 UI 要顯示「—」而不是「$0」，可以改成回傳 `null`，並把回傳型別標成 `number | null`，讓 TypeScript 強制呼叫端處理這個情況。

這段修正我還沒實際跑過。目前工作目錄裡沒有這個檔案，也沒有測試環境。

建議加一個 `averagePrice([])` 的單元測試，避免同樣的問題再發生。