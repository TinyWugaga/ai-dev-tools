空陣列時改為回傳 `0`：

```diff
 export function averagePrice(items: { price: number }[]) {
+  if (items.length === 0) return 0
   const total = items.reduce((sum, item) => sum + item.price, 0)
   return total / items.length
 }
```

我假設呼叫端把「沒有商品」視為均價 0。如果 UI 需要區分「沒有資料」和「均價真的是 0」（例如顯示「—」而非「$0」），改成 `return null` 比較好，回傳型別會變成 `number | null`，由 TypeScript 強制呼叫端處理。

這段修改只貼在這裡，沒有寫入檔案，也沒有實際跑過測試。

建議補一個空陣列的 unit test，防止之後重構時 `NaN` 又跑回來。