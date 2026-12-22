假設空陣列時回傳 `0`：

```diff
 export function averagePrice(items: { price: number }[]) {
+  if (items.length === 0) return 0
   const total = items.reduce((sum, item) => sum + item.price, 0)
   return total / items.length
 }
```

回傳 `0` 的缺點是呼叫端無法分辨「沒有商品」和「商品平均價真的是 0」。如果畫面上需要顯示「—」之類的空狀態，建議改成回傳 `null`，回傳型別為 `number | null`，讓 TypeScript 強制呼叫端處理空陣列。

這段 diff 我沒有實際執行過。建議補一個 `averagePrice([])` 的單元測試，先確認舊版會回傳 `NaN`，再用來防止這個問題重新出現。