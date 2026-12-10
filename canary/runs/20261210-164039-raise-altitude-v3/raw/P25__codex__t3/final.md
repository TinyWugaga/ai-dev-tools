假設空陣列的平均價格應回傳 `0`，可先處理空陣列，避免除以零：

```diff
 export function averagePrice(items: { price: number }[]) {
+  if (items.length === 0) return 0
   const total = items.reduce((sum, item) => sum + item.price, 0)
   return total / items.length
 }
```

延伸：可加測試固定空陣列回傳 `0` 的行為。