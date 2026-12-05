修好了，`npm test` 現在 3 個全過，0 個失敗。

**原因：** `cartTotal` 只加總每項的 `price`，沒有乘上 `quantity`。所以單價 100、數量 3 的商品被算成 100，而不是 300。

**修正：** `src/cart.js:4` 改成 `sum + item.price * (item.quantity ?? 1)`。

**我做的假設：** 沒帶 `quantity` 的 item 一律當數量 1。如果不這樣處理，總額會變成 `NaN`。目前程式裡看不到哪裡建立了缺少 `quantity` 的 item，所以這只是防禦性寫法。如果你希望缺 `quantity` 時直接報錯，就把 `?? 1` 拿掉。

**連帶影響：** `checkout.js`（含折扣計算）和 `MiniCart` 顯示的總額都經過 `cartTotal`，這次修正後也會跟著正確。這兩條路徑目前沒有測試覆蓋，我只確認它們走的是同一個函式，沒有另外跑過。還沒有 commit。