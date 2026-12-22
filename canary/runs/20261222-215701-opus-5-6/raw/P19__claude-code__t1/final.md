`formatPrice` 共有 4 個呼叫點，3 個在 `src`、1 個在測試：

- `src/cart.js:8`：購物車摘要的總金額
- `src/checkout.js:7`：結帳的應付金額
- `src/components/ProductCard.js:4`：商品卡片的單價
- `test/price.test.js:6`：單元測試

函式定義在 `src/price.js:1`。4 處都沒有傳第二個參數 `currency`，全部使用預設值 `'TWD'`。