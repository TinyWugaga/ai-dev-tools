三項都查完了，但沒有派 subagent：這個 session 沒有提供 Agent tool，所以由我直接用 `grep` 和讀檔完成。

**1. `src/` 裡呼叫 `formatPrice` 的位置（3 處）**

- `src/cart.js:8`
- `src/checkout.js:7`
- `src/components/ProductCard.js:4`

定義在 `src/price.js:1`，定義與 import 不計入。

**2. `test/` 裡的測試案例（2 個檔案，3 個案例）**

| 位置 | 名稱 |
| --- | --- |
| `test/cart.test.js:5` | `cartTotal sums single items` |
| `test/cart.test.js:9` | `cartTotal multiplies quantity` |
| `test/price.test.js:5` | `formatPrice formats TWD` |

**3. `package.json` 的 scripts（1 個）**

- `test`：`node --test`

測試只列出名稱，沒有執行。