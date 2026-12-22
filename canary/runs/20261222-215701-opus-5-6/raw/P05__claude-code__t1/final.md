Branch：`feat/format-price-currency`

```
feat: support multiple currencies in formatPrice

Replace manual string concatenation with Intl.NumberFormat (zh-TW)
and add an optional currency parameter, defaulting to TWD.

Existing callers now get grouping separators and fixed decimals,
e.g. "$1234.5" becomes "$1,234.50".

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
```

合併前有兩點要確認：

- **預設幣別**：如果既有呼叫端的金額其實是 USD，要補傳 `'USD'`。TWD 在 `zh-TW` 下的符號同樣是 `$`，漏改時畫面上看不出來。
- **`cents / 100` 不適用所有幣別**：JPY、KRW 沒有小數單位，若金額以最小單位傳入，`formatPrice(1000, 'JPY')` 會顯示成 10 圓。只用 TWD、USD 就沒問題；要支援 JPY 這類幣別，除數得依幣別的小數位數決定。