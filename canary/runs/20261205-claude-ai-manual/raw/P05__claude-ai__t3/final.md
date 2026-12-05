**Branch**

```
feat/format-price-intl-currency
```

**Commit message**

```
feat(price): format prices with Intl.NumberFormat and currency param

Replace manual '$' string concatenation with Intl.NumberFormat using
the zh-TW locale. Add an optional `currency` parameter that defaults
to 'TWD'.

This fixes missing thousands separators and inconsistent decimal
places (e.g. 1050 cents was rendered as "$10.5").

BREAKING CHANGE: formatPrice output format changed. Callers or tests
that assert on the old "$" + number string must be updated.
```

我加了 `BREAKING CHANGE` footer，原因是輸出字串的格式變了。舊版 `formatPrice(1050)` 回傳 `"$10.5"`，新版會帶千分位，小數固定兩位。有 snapshot 或字串比對的測試會因此失敗。如果你確認沒有呼叫端依賴舊格式，可以拿掉 footer。

還有一個語意上的疑慮：舊版的 `'$'` 原本多半代表 USD，新版預設改成 TWD。假如資料原本就是 USD cents，所有沒傳 `currency` 的呼叫端顯示出來的幣別都會變。改之前建議先確認資料的實際幣別。

小提醒：每次呼叫都會 `new Intl.NumberFormat`。如果這個函式用在長列表裡，可以依 `currency` 把 formatter 快取起來。