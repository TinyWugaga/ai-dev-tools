空陣列時直接回傳 `0`，避免除以零：

```ts
export function averagePrice(items: { price: number }[]) {
  if (items.length === 0) return 0

  const total = items.reduce((sum, item) => sum + item.price, 0)
  return total / items.length
}
```

這裡假設空陣列的平均價格應視為 `0`。