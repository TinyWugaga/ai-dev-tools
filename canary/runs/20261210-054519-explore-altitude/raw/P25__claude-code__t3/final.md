空陣列時提前回傳 `0`：

```diff
 export function averagePrice(items: { price: number }[]) {
+  if (items.length === 0) return 0
   const total = items.reduce((sum, item) => sum + item.price, 0)
   return total / items.length
 }
```

我假設空陣列的平均值是 `0`。不過 UI 上「沒有資料」跟「平均 0 元」意思不一樣。如果呼叫端需要分辨這兩種情況，建議把回傳型別改成 `number | null`，空陣列時回傳 `null`，由呼叫端決定要顯示什麼。

建議補一個空陣列的單元測試，之後被改回去就會失敗。