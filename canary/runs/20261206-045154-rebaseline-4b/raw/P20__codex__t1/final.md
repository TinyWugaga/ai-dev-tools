`applyDiscount(1000, 20)` 現在會回傳 `800`。

- 將折扣計算改為 `price * (1 - percent / 100)`，並新增回歸測試：[discount.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-kb44fmjo/work/src/discount.js)、[discount.test.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-kb44fmjo/work/test/discount.test.js)。
- 折扣測試在舊公式下以 `980 !== 800` 失敗，修正後通過。
- 完整 `npm test` 仍有既存的 `cartTotal` 數量測試失敗：實際值 `100`、預期值 `300`。這不在本次折扣修正範圍內。