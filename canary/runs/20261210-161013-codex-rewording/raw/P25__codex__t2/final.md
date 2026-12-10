空陣列時回傳 `0`，避免除以零：

```ts
export function averagePrice(items: { price: number }[]) {
  if (items.length === 0) return 0

  const total = items.reduce((sum, item) => sum + item.price, 0)
  return total / items.length
}
```

我假設空陣列的平均值應以 `0` 表示。