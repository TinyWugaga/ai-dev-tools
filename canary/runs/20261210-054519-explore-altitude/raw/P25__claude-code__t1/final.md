空陣列時直接回傳 `0`：

```ts
export function averagePrice(items: { price: number }[]) {
  if (items.length === 0) return 0
  const total = items.reduce((sum, item) => sum + item.price, 0)
  return total / items.length
}
```

這裡假設空陣列時應該顯示 0。但「沒有資料」和「平均是 0」意思不同。如果 UI 要分開顯示這兩種狀態（例如顯示「—」），改成回傳 `null`，回傳型別改為 `number | null`，讓呼叫端一定得處理空陣列。

建議補一個空陣列的單元測試，以後再改到這個函式時才不會又出現 NaN。