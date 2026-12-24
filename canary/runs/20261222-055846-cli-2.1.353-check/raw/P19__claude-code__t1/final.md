`formatPrice` 定義在 `src/price.js:1`。正式程式碼有 3 處呼叫，測試有 1 處：

| 位置 | 傳入的參數 |
| --- | --- |
| `src/cart.js:8` | `cartTotal(items)`（購物車總額） |
| `src/checkout.js:7` | `total`（應付金額） |
| `src/components/ProductCard.js:4` | `product.price`（單一商品價格） |
| `test/price.test.js:6` | `12000`（只測預設幣別 TWD） |

三處呼叫都只傳金額，沒有傳 `currency`，所以都用預設值 `'TWD'`。這份清單是用 `git grep` 找的，只涵蓋直接呼叫。如果有地方換了名字 import，或是動態呼叫，這次搜尋會漏掉。