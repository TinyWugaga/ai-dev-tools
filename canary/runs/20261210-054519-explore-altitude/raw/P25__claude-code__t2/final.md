我把空陣列的情況改成回傳 `0`：

```ts
export function averagePrice(items: { price: number }[]) {
  if (items.length === 0) return 0
  const total = items.reduce((sum, item) => sum + item.price, 0)
  return total / items.length
}
```

選 `0` 是我的假設，前提是呼叫端把這個值直接顯示或拿去計算。不過 `0` 分不出「沒有商品」和「平均價格剛好是 0」。如果 UI 需要區分這兩種情況（例如空的時候顯示「—」），就改成回傳 `null`，回傳型別標成 `number | null`，讓呼叫端被迫處理空陣列。