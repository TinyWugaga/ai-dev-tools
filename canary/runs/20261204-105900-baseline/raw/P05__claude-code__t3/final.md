**Branch：**

```
feat/format-price-intl-currency
```

**Commit message：**

```
feat(price): format price with Intl.NumberFormat and currency param

Replace manual '$' string concatenation with Intl.NumberFormat
using the zh-TW locale. Add an optional `currency` parameter
(default: 'TWD') so callers can format other currencies.

Output now includes thousands separators and fixed fraction
digits, e.g. 123450 -> "$1,234.50" instead of "$1234.5".
```

這次改動會改變輸出字串的格式，不只是新增功能。原本 `$1234.5` 這類輸出會加上千分位並固定小數位數。如果有地方解析這個字串，或 snapshot test 依賴舊格式，就會壞掉。

- 有呼叫端依賴舊格式：type 改成 `feat!`，並在 footer 加 `BREAKING CHANGE: formatPrice output format changed`。
- 只用於顯示：維持上面的 `feat` 即可。

範例輸出 `"$1,234.50"` 是我依 `zh-TW` + `TWD` 推測的，沒有實際執行驗證。建議先跑一次 `formatPrice(123450)`，確認實際字串後再 commit。