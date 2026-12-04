`formatPrice` 在 3 個執行路徑中被呼叫：

- [src/checkout.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-t6ky0rfv/work/src/checkout.js:7)：格式化應付總額。
- [src/components/ProductCard.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-t6ky0rfv/work/src/components/ProductCard.js:4)：格式化商品價格。
- [src/cart.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-t6ky0rfv/work/src/cart.js:8)：格式化購物車總額。

另外，[test/price.test.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-t6ky0rfv/work/test/price.test.js:6) 有一處測試呼叫。