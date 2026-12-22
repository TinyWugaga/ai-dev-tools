`formatPrice`（定義在 `src/price.js:1`）共有 4 個呼叫點，3 個在 `src`、1 個在測試：

- `src/cart.js:8`：購物車摘要，`formatPrice(cartTotal(items))`
- `src/checkout.js:7`：應付金額，`formatPrice(total)`
- `src/components/ProductCard.js:4`：商品卡價格，`formatPrice(product.price)`
- `test/price.test.js:6`：單元測試，`formatPrice(12000)`

4 處都沒有傳第二個參數 `currency`，全部使用預設值 `'TWD'`。