**Branch**

```
feat/format-price-currency
```

**Commit message**

```
feat: support currency in formatPrice via Intl.NumberFormat

Add an optional `currency` parameter (default: TWD) and format with the
zh-TW locale instead of concatenating a "$" prefix.

Output for existing callers changes: amounts now include thousands
separators and fixed decimals, e.g. "$1234.5" becomes "$1,234.50".
```

merge 前要確認既有呼叫端的金額原本是不是 TWD。TWD 在 zh-TW 下的符號同樣是 `$`，如果原本是 USD，畫面上看不出幣別已經變了，這些呼叫端要明確傳入 `'USD'`（會顯示為 `US$`）。