```
feat(format): format price with Intl.NumberFormat and currency param
```

Branch: `feat/format-price-intl-currency`

如果需要 commit body：

```
Replace string concatenation with Intl.NumberFormat (zh-TW locale).
Add optional `currency` parameter, defaulting to 'TWD'.
```

這次改動有兩處需要確認：

- **輸出格式變了**：原本固定是 `$12.5`，現在預設是 TWD 格式，例如 `$12.50`，實際字串依執行環境的 ICU 而定。既有的測試、snapshot 或依賴舊字串的程式碼會壞。如果有呼叫端依賴舊格式，type 應改成 `feat(format)!:`，並在 body 加上 `BREAKING CHANGE:`。
- **TWD 的小數位數**：`cents / 100` 的寫法是把 TWD 當成有分位的幣別。不同 ICU 版本對 TWD 的 minor unit 是 0 還是 2 處理不一，我沒實際跑過，不確定你的環境會輸出幾位小數。建議先確認 `cents` 在 TWD 情境下是不是真的以 1/100 元為單位。