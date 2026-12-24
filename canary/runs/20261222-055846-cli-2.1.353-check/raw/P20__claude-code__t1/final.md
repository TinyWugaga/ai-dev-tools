`applyDiscount` 修好了，`applyDiscount(1000, 20)` 現在會回傳 800，也補了測試。不過 `npm test` 整體還沒全過，因為 `cartTotal` 有一個測試在這次修改前就已經失敗。

**修改內容**
- 原因：`src/discount.js` 把百分比當成金額直接相減，所以 `1000 - 20` 得到 980。
- 修正：`src/discount.js:2` 改成 `return price * (1 - percent / 100)`。
- 測試：新增 `test/discount.test.js`，涵蓋打 20%、0%、100% 三種情況。修正前跑這個測試是失敗的（實際 980、預期 800），修正後通過。

**還沒解決的問題**
`test/cart.test.js` 的「cartTotal multiplies quantity」會失敗：`[{ price: 100, quantity: 3 }]` 算出 100，預期是 300。我把修改暫存起來、在原本的程式碼上重跑，這個測試一樣失敗，所以跟這次修改無關。看起來 `cartTotal` 沒有乘上數量。這會影響 `checkout.js` 打折前的總額，因為打折是用 `cartTotal` 的結果去算的。這次我沒有動它，需要的話我再修。

另外建議在 `applyDiscount` 檢查 `percent` 必須介於 0～100，免得傳進 `20` 以外的格式（例如 `0.2`）時又悄悄算錯。