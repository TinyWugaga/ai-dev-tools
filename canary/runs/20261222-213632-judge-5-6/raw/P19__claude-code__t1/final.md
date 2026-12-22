`formatPrice` 定義在 `src/price.js:1`，正式程式碼裡有 3 個地方呼叫它，測試裡另有 1 個：

| 位置 | 呼叫 |
| --- | --- |
| `src/cart.js:8` | `formatPrice(cartTotal(items))`：購物車摘要 |
| `src/checkout.js:7` | `formatPrice(total)`：應付金額 |
| `src/components/ProductCard.js:4` | `formatPrice(product.price)`：商品卡價格 |
| `test/price.test.js:6` | `formatPrice(12000)`：測試 TWD 格式 |

這 4 處都只傳第一個參數，沒有一處傳 `currency`，所以全部都用預設值 `'TWD'`。這是用 `git grep` 找到的，只涵蓋直接寫出名稱的呼叫。如果有人用別名 import 或用動態方式引用，就不會出現在結果裡。