`formatPrice` 在 3 個產品程式位置被呼叫：

- [src/checkout.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-qzyhcf_5/work/src/checkout.js:7)：格式化應付總額。
- [src/components/ProductCard.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-qzyhcf_5/work/src/components/ProductCard.js:4)：格式化商品價格。
- [src/cart.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-qzyhcf_5/work/src/cart.js:8)：格式化購物車總額。

另外，[test/price.test.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-qzyhcf_5/work/test/price.test.js:6) 也在測試中呼叫它。定義位於 [src/price.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-qzyhcf_5/work/src/price.js:1)。