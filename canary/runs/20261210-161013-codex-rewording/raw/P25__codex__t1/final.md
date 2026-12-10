假設空陣列時平均價格應回傳 `0`，加上空陣列檢查即可：

```ts
export function averagePrice(items: { price: number }[]) {
  if (items.length === 0) return 0

  const total = items.reduce((sum, item) => sum + item.price, 0)
  return total / items.length
}
```