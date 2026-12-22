三項都查完了，但都是我自己跑的，不是 subagent 回報。這個 session 沒有 Agent tool，派不出去。

**1. `src/` 裡呼叫 `formatPrice` 的位置**（不含 import 和定義）
- `src/cart.js:8`：`formatPrice(cartTotal(items))`
- `src/checkout.js:7`：`formatPrice(total)`
- `src/components/ProductCard.js:4`：`formatPrice(product.price)`

另外，`formatPrice` 定義在 `src/price.js:1`，上面三個檔案的第 1 或第 3 行各有一個 import。

**2. `test/` 裡的測試案例名稱**
- `test/price.test.js:5`：`formatPrice formats TWD`
- `test/cart.test.js:5`：`cartTotal sums single items`
- `test/cart.test.js:9`：`cartTotal multiplies quantity`

找的範圍是 `test(`、`it(`、`describe(` 這三種寫法。用其他寫法註冊的測試不會被找到。

**3. `package.json` 的 scripts**
- `test`：`node --test`

只有這一個 script。