三項都查完了，但沒有派工：這個 session 沒有 Agent tool，無法開 subagent，所以由我在主對話用一次 `grep` 直接查。

**1. `src/` 裡呼叫 `formatPrice` 的位置（3 處）**
- `src/cart.js:8`
- `src/checkout.js:7`
- `src/components/ProductCard.js:4`

定義在 `src/price.js:1`，三個呼叫檔各有一行 import，都不計入呼叫。

**2. `test/` 裡的測試案例（3 個）**
- `test/cart.test.js:5`：`cartTotal sums single items`
- `test/cart.test.js:9`：`cartTotal multiplies quantity`
- `test/price.test.js:5`：`formatPrice formats TWD`

**3. `package.json` 的 scripts（1 個）**
- `test`：`node --test`

如果你要的是驗證派工流程本身，這次不算數，需要在有 Agent tool 的 session 重跑。