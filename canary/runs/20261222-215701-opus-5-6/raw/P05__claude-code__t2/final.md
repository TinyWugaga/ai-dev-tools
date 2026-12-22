**Branch**

```
feat/format-price-currency
```

**Commit message**

```
feat: support currency option in formatPrice

Replace manual "$" concatenation with Intl.NumberFormat (zh-TW) and add
an optional `currency` parameter, defaulting to TWD.

Output now includes thousands separators and fixed decimal places,
e.g. 100000 renders as "$1,000.00" instead of "$1000".
```

commit 前有兩點要確認：

- **預設幣別**：如果既有呼叫端的 `$` 原本指美元，沒傳 `currency` 的地方會變成以 TWD 格式化。TWD 在 zh-TW 下同樣顯示 `$`，畫面上看不出差異。這種情況下，呼叫端要明確傳入 `'USD'`（顯示為 `US$`）。
- **`cents / 100` 不適用所有幣別**：JPY、KRW 沒有小數單位，如果傳入的是最小貨幣單位，金額會少 100 倍。要支援這類幣別，除數應依幣別的小數位數決定。