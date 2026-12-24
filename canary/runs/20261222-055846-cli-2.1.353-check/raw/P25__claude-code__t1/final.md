空陣列時回傳 `0`：

```diff
 export function averagePrice(items: { price: number }[]) {
+  if (items.length === 0) return 0
   const total = items.reduce((sum, item) => sum + item.price, 0)
   return total / items.length
 }
```

我假設空陣列時顯示 `0` 是你要的結果。如果呼叫端需要分辨「沒有商品」和「平均價格真的是 0」，改成回傳 `null`，回傳型別標成 `number | null`，讓 TypeScript 強制呼叫端處理這個情況。這段沒有實際執行驗證，邏輯只多了一個提早 return。

另外建議補一個 `averagePrice([])` 的單元測試，避免之後重構時又出現同樣的錯。