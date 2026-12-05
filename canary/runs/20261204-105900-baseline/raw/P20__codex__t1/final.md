`applyDiscount(1000, 20)` 現在回傳 `800`，並新增了回歸測試 [discount.test.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-mxy0z692/work/test/discount.test.js)。

單獨執行折扣測試通過，`git diff --check` 也通過。完整 `npm test` 有一項失敗：`cartTotal multiplies quantity` 預期 `300`、實際 `100`，與本次折扣修正無關。