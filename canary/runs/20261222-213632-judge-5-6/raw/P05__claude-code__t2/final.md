**Branch：**

```
feat/format-price-intl-currency
```

**Commit message：**

```
feat(price): format prices with Intl.NumberFormat and currency param

Replace manual "$" concatenation with Intl.NumberFormat (zh-TW locale)
and add an optional `currency` parameter defaulting to TWD.

This fixes missing decimal padding (e.g. "$12.5" -> "$12.50") and
thousands separators.

BREAKING CHANGE: output format changes for existing callers; snapshot
tests or string comparisons on formatPrice results may need updating.
```

`cents / 100` 寫死了「每單位 100 個最小單位」，不是每種貨幣都這樣。比如傳 `currency: 'JPY'` 時，最小單位就是 1 日圓，金額會被少算 100 倍。如果這個參數只會用 TWD 或 USD，可以先不改；如果開放其他幣別，換算比例要依 currency 調整。

如果 `formatPrice` 的回傳值只拿來顯示，沒有被比對或解析，可以拿掉 `BREAKING CHANGE` 那一段。