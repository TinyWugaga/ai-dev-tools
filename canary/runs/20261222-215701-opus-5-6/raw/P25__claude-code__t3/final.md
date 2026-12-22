空陣列時改為回傳 `null`，讓呼叫端明確處理「沒有平均值」：

```diff
-export function averagePrice(items: { price: number }[]) {
+export function averagePrice(items: { price: number }[]): number | null {
+  if (items.length === 0) return null
   const total = items.reduce((sum, item) => sum + item.price, 0)
   return total / items.length
 }
```

我選 `null` 而不是 `0`，因為 `0` 會跟「平均價格真的是 0 元」混在一起，UI 可能因此顯示錯誤的 $0。代價是回傳型別變成 `number | null`，在 `strictNullChecks` 下，直接拿結果做運算的呼叫端會出現型別錯誤，需要補上處理，例如 `averagePrice(items) ?? '—'`。如果你的情境中空清單就該算 0，把 `return null` 換成 `return 0`，並把回傳型別改回 `number` 即可。

以上修改只寫在這裡，沒有寫入檔案，也沒有跑過測試。

建議補一個空陣列的測試案例，防止之後重構時 `NaN` 再次出現。