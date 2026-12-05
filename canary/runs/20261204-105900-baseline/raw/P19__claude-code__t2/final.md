`formatPrice` 定義在 `src/price.js:1`。在正式程式碼裡有 3 個地方呼叫它，測試裡有 1 個：

| 位置 | 呼叫 |
| --- | --- |
| `src/cart.js:8` | `formatPrice(cartTotal(items))` |
| `src/checkout.js:7` | `formatPrice(total)` |
| `src/components/ProductCard.js:4` | `formatPrice(product.price)` |
| `test/price.test.js:6` | `formatPrice(12000)`（測試） |

這三處都只傳第一個參數 `cents`，所以 `currency` 一律用預設值 `'TWD'`。

這次只用文字搜尋找 `formatPrice` 這個名稱。如果有人把它改名 import、透過 re-export 間接引用，或用動態方式呼叫，這次搜尋都抓不到。