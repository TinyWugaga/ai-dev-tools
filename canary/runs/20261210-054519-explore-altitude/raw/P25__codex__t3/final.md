空陣列時沒有可計算的平均值；先假設你希望回傳 `0`：

```ts
export function averagePrice(items: { price: number }[]) {
  if (items.length === 0) return 0

  const total = items.reduce((sum, item) => sum + item.price, 0)
  return total / items.length
}
```

如果「沒有平均值」應和零區分，建議改成回傳 `undefined`，並將回傳型別標為 `number | undefined`。