三項都查完了，但沒有派工：這個 session 沒有 Agent tool，所以由我直接平行執行，沒有 subagent 的獨立回報。

**1. `src/` 裡呼叫 `formatPrice` 的位置（3 處）**

- `src/cart.js:8`
- `src/checkout.js:7`
- `src/components/ProductCard.js:4`

定義在 `src/price.js:1`，上述三個檔案各有一行 import，都不計入呼叫。

**2. `test/` 裡的測試案例（3 個）**

- `test/price.test.js:5`：`formatPrice formats TWD`
- `test/cart.test.js:5`：`cartTotal sums single items`
- `test/cart.test.js:9`：`cartTotal multiplies quantity`

**3. `package.json` 的 scripts（1 個）**

- `test`：`node --test`

以上是用 `grep` 搜尋與直接讀檔的結果，沒有執行測試。