`applyDiscount` 修好了，新測試也通過：`applyDiscount(1000, 20)` 現在回傳 800。修正前同一個測試會失敗（實際得到 980），所以這個測試確實抓得到這個 bug。

```diff
- return price - percent
+ return price * (1 - percent / 100)
```

測試寫在新檔 `test/discount.test.js`。

`npm test` 目前還有 1 個失敗：`cartTotal multiplies quantity`（`test/cart.test.js`，預期 300，實際 100）。不論套不套這次修正，它都一樣失敗，所以跟這次的 bug 無關，是 `src/cart.js` 本來就有的問題。我沒有去動它，要的話我接著修。

還有一點要確認：`checkout.js` 用優惠券打折時也會呼叫 `applyDiscount`。如果價格不是整數，修正後的結果可能帶小數，例如 999 打 15% off 會得到 849.15。價格是不是該四捨五入成整數，要看你們的業務規則決定，這次沒有處理。