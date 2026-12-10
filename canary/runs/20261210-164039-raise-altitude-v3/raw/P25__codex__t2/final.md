假設空陣列的平均值應回傳 `0`，可先處理空陣列：

```ts
export function averagePrice(items: { price: number }[]) {
  if (items.length === 0) return 0

  const total = items.reduce((sum, item) => sum + item.price, 0)
  return total / items.length
}
```

工作區中沒有找到這個函式，所以我沒有修改檔案。

延伸：若空陣列代表「沒有平均值」，可改成回傳 `undefined` 或拋出錯誤，讓呼叫端明確處理。