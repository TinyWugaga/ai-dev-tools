**Branch：** `feat/format-price-currency`

**Commit message：**

```
feat(format): support currency option in formatPrice

Replace manual '$' string concatenation with Intl.NumberFormat
using the zh-TW locale. Add an optional `currency` parameter
(default: 'TWD') so callers can format other currencies.

Output now follows locale rules, e.g. fixed fraction digits
and thousands separators ("$1,234.50" instead of "$1234.5").
```

輸出格式改變了，既有呼叫端會受影響，例如 snapshot 測試、寫死字串的比對。所以 body 刻意寫出前後對照，方便 reviewer 注意到。如果專案把這類改動視為 breaking，type 改成 `feat!` 或加 `BREAKING CHANGE:` footer。

設計上有一個疑慮：參數名稱 `cents` 假設每種貨幣都是 1/100 進位，但 JPY 這類沒有小數位的貨幣傳進來會被多除 100。建議之後改成接收主單位金額，或依貨幣的小數位數換算。

訊息裡 `"$1,234.50"` 這個輸出範例是依 CLDR 對 zh-TW／TWD 的預設推估的，我沒有實際跑過。commit 前請在你的環境用 `formatPrice(123450)` 確認一下。