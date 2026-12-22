空陣列時回傳 `0`：

```ts
export function averagePrice(items: { price: number }[]) {
  if (items.length === 0) return 0

  const total = items.reduce((sum, item) => sum + item.price, 0)
  return total / items.length
}
```

延伸：可加測試涵蓋空陣列，避免再次回傳 `NaN`。