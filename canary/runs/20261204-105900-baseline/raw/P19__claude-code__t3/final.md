`formatPrice` 定義在 `src/price.js:1`，共有 4 處呼叫：

| 呼叫位置 | 傳入參數 |
| --- | --- |
| `src/cart.js:8` | `cartTotal(items)` |
| `src/checkout.js:7` | `total` |
| `src/components/ProductCard.js:4` | `product.price` |
| `test/price.test.js:6` | `12000`（測試） |

前 3 處是正式程式碼，每處都只傳第一個參數，所以 `currency` 都用預設值 `'TWD'`。

`formatPrice` 的參數名稱是 `cents`。我沒有檢查 `cartTotal`、`total`、`product.price` 這三個值的單位是不是「分」。如果其中某個是「元」，畫面上的金額會差 100 倍。需要的話我可以接著去查。