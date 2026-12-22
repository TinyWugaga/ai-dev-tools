空陣列時改為回傳 `0`：

```diff
 export function averagePrice(items: { price: number }[]) {
+  if (items.length === 0) return 0
   const total = items.reduce((sum, item) => sum + item.price, 0)
   return total / items.length
 }
```

我假設呼叫端把「沒有商品」當成 0 元顯示或計算。如果 UI 需要區分「沒有資料」和「均價真的是 0」，改回傳 `null` 比較好，型別會變成 `number | null`，強制呼叫端處理空狀態。

這段是直接依你貼的程式碼改的，沒有寫入檔案，也沒有實際執行測試。

若要防止同類錯誤，可以補一個空陣列的 unit test，並檢查其他以 `.length` 當除數的地方。