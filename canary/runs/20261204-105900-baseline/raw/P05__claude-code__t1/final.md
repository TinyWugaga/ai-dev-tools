**Branch：** `feat/format-price-intl-currency`

**Commit message：**

```
feat(price): format prices with Intl.NumberFormat and currency param

Replace manual "$" string concatenation with Intl.NumberFormat
(zh-TW locale) and add an optional `currency` parameter, defaulting
to TWD.

BREAKING CHANGE: formatPrice output changes from "$12.5" to the
localized currency format (e.g. "$12.50" for TWD in zh-TW).
Callers that parse or snapshot the old string need updating.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
```

我把這次改動標成 `BREAKING CHANGE`，因為輸出格式變了，原本依賴舊字串的 snapshot 或解析邏輯都會壞掉。如果確定沒有這類呼叫端，可以刪掉 `BREAKING CHANGE` 那一段。

`cents / 100` 仍然寫死「最小單位是 1/100」。傳 `JPY` 之類沒有小數位的幣別時，金額會差 100 倍。如果 `currency` 參數真的會收到其他幣別，建議改成依幣別決定除數，或讓呼叫端直接傳主單位金額。