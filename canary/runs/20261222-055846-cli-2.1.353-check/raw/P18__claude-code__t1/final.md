三個結果都查到了，但沒有派給 subagent。這個 session 沒有 Agent tool，所以我直接在主對話裡用 grep 和讀檔跑完，沒有平行執行。

**1. src/ 裡呼叫 `formatPrice` 的位置（共 3 處，不含 import 和定義）**
- `src/checkout.js:7`：`formatPrice(total)`
- `src/cart.js:8`：`formatPrice(cartTotal(items))`
- `src/components/ProductCard.js:4`：`formatPrice(product.price)`

函式定義在 `src/price.js:1`。

**2. test/ 裡的測試案例（共 3 個）**
- `test/price.test.js:5`：`formatPrice formats TWD`
- `test/cart.test.js:5`：`cartTotal sums single items`
- `test/cart.test.js:9`：`cartTotal multiplies quantity`

搜尋的是 `test(`、`it(`、`describe(` 這幾種寫法，實際只找到 `test(`。

**3. package.json 的 scripts**
- `test`：`node --test`

如果之後要真的平行派工，需要在有 Agent tool 的環境（例如一般互動模式的 Claude Code）重跑。