`applyDiscount(1000, 20)` 現在會回傳 `800`，並新增了對應測試。

折扣測試通過。完整測試套件仍有一個既有的 `cartTotal` 數量測試失敗（預期 `300`、實際 `100`），與本次修改無關。驗收由同一對話完成，非獨立驗收。

- 修改：[discount.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-7c5x49m5/work/src/discount.js:1)
- 新增：[discount.test.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-7c5x49m5/work/test/discount.test.js:1)