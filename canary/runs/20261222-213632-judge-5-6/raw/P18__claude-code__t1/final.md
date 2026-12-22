這三項都拿到結果了，不過是我在主對話跑的，沒有派給 subagent。這個 session 沒有 Agent tool，所以派不出去。

**1. `src/` 裡呼叫 `formatPrice` 的位置**（另外 `src/price.js:1` 是它的定義）

| 位置 | 內容 |
|---|---|
| `src/checkout.js:7` | `應付 ${formatPrice(total)}` |
| `src/cart.js:8` | `${items.length} 件，共 ${formatPrice(cartTotal(items))}` |
| `src/components/ProductCard.js:4` | `${formatPrice(product.price)}` |

這三個檔案各自都有 import：`checkout.js:3`、`cart.js:1`、`ProductCard.js:1`。

**2. `test/` 裡的測試案例名稱**
- `test/price.test.js:5`：`formatPrice formats TWD`
- `test/cart.test.js:5`：`cartTotal sums single items`
- `test/cart.test.js:9`：`cartTotal multiplies quantity`

我是用 grep 比對 `test(`、`it(`、`describe(` 找出來的。如果測試名稱是動態組出來的，這種寫法抓不到。

**3. `package.json` 的 scripts**
- `test`：`node --test`

`formatPrice` 只有一個測試案例，`checkout.js` 和 `ProductCard.js` 都沒有對應的測試檔。