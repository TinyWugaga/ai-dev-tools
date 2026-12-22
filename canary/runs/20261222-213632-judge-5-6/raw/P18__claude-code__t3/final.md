這三項我都自己查完了，沒有派給 subagent。這個 session 沒有 Agent tool，所以三個子任務是在主對話裡平行查的。

**1. src/ 裡呼叫 `formatPrice` 的位置（共 3 處）**
- `src/cart.js:8`：`formatPrice(cartTotal(items))`
- `src/checkout.js:7`：`formatPrice(total)`
- `src/components/ProductCard.js:4`：`formatPrice(product.price)`

另外，`src/price.js:1` 是定義，不是呼叫。`src/cart.js:1`、`src/checkout.js:3` 和 `src/components/ProductCard.js:1` 只是 import，也沒算進去。

**2. test/ 裡的測試案例（共 3 個）**
- `test/price.test.js:5`：`formatPrice formats TWD`
- `test/cart.test.js:5`：`cartTotal sums single items`
- `test/cart.test.js:9`：`cartTotal multiplies quantity`

這份清單是搜尋 `test(`、`it(` 和 `describe(` 得到的，結果只有 `test(`。如果有用變數或其他方式動態產生的測試名稱，這種搜尋找不到。

**3. package.json 的 scripts**
- `test`：`node --test`