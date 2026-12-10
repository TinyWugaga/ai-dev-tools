空陣列時改成回傳 `0`：

```ts
export function averagePrice(items: { price: number }[]) {
  if (items.length === 0) return 0
  const total = items.reduce((sum, item) => sum + item.price, 0)
  return total / items.length
}
```

我假設空陣列的平均價格顯示成 `0` 就可以。要注意，回傳 `0` 時，呼叫端分不出「沒有商品」和「商品平均價格是 0」這兩種情況。如果 UI 需要分開顯示這兩種狀態（例如顯示「—」），改成回傳 `number | null` 比較好，讓 TypeScript 逼呼叫端處理空值的情況。

這段程式碼不在工作目錄裡，我沒有實際執行驗證。

建議幫 `averagePrice` 加一個空陣列的單元測試，免得之後又出現 NaN。