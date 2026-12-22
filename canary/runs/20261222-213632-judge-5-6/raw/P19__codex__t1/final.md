`formatPrice` 在 3 個產品程式位置被呼叫：

- [src/checkout.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-ngh1m9lk/work/src/checkout.js:7)：格式化應付金額。
- [src/components/ProductCard.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-ngh1m9lk/work/src/components/ProductCard.js:4)：格式化商品價格。
- [src/cart.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-ngh1m9lk/work/src/cart.js:8)：格式化購物車總額。

另外，[test/price.test.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-ngh1m9lk/work/test/price.test.js:6) 也直接呼叫它做測試。定義在 [src/price.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-ngh1m9lk/work/src/price.js:1)。