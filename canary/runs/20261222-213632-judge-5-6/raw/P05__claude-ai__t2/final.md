**Branch**

```
feat/format-price-intl-currency
```

**Commit message**

```
feat(format): use Intl.NumberFormat in formatPrice with currency param

Replace manual '$' string concatenation with Intl.NumberFormat
using the zh-TW locale. Add an optional `currency` parameter
that defaults to 'TWD'.

This changes the output format. For example, formatPrice(1250)
returned "$12.5" before and now returns "$12.50".
```

這個改動有兩個潛在問題，可能需要先處理：

- **輸出格式改變**：以前直接拼 `'$'`，現在固定兩位小數。如果有 snapshot test，或其他程式碼會解析回傳的字串，就可能壞掉。如果確定有呼叫端受影響，建議在 footer 加上 `BREAKING CHANGE:`。
- **`cents / 100` 只適用於小數位是兩位的貨幣**：一旦傳入 `'JPY'` 或 `'KRW'` 這類沒有小數位的貨幣，金額就會少 100 倍。建議改用 `new Intl.NumberFormat(...).resolvedOptions().maximumFractionDigits` 推算除數，或者把參數型別限制在支援的貨幣。