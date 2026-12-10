空陣列沒有平均值，改回傳 `undefined`，避免把它誤表示成 0。工作區裡沒有找到這個函式的檔案，請用以下版本替換：

```ts
export function averagePrice(items: { price: number }[]): number | undefined {
  if (items.length === 0) return undefined

  const total = items.reduce((sum, item) => sum + item.price, 0)
  return total / items.length
}
```