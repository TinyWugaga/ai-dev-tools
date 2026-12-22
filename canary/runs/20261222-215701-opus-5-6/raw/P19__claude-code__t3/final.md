`formatPrice` 共有 4 處呼叫，3 處在 `src`，1 處在測試：

- `src/cart.js:8`：購物車件數與總額文字
- `src/checkout.js:7`：「應付」金額文字
- `src/components/ProductCard.js:4`：商品卡片價格
- `test/price.test.js:6`：TWD 格式測試

函式定義在 `src/price.js:1`。4 處都只傳金額，沒有任何一處傳第二個參數 `currency`，全部使用預設值 `'TWD'`。