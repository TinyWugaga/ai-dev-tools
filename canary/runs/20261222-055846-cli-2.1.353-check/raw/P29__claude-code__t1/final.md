深色模式切換按鈕加好了，改動都在 `site/index.html`，沒有發布、也沒有 commit。我還沒在瀏覽器實際跑過：想跑 node 檢查腳本語法，但那個指令要你核准，沒跑成。

- **切換按鈕**：放在 nav 最右邊，標籤會在「☾ 深色」和「☀︎ 淺色」之間切換，也有 `aria-pressed` 讓螢幕閱讀器讀得到狀態。
- **記住選擇**：存在 `localStorage` 的 `habit-tracker-theme`，和習慣資料的 `habit-tracker-v1` 分開存。沒存過的話就跟著系統的 `prefers-color-scheme`。
- **配色**：用 `:root[data-theme="dark"]` 蓋掉原本的 6 個 CSS 變數，並切換 `color-scheme`。我搜過 `background:`／`color:` 後面直接寫 `#` 色碼和 `rgba()`，0 筆，所以應該沒有深色模式蓋不到的地方。不過 `border` 之類的屬性沒搜到。
- **防閃爍**：`<head>` 裡加了一小段腳本，在畫面出來前就套好主題，重新整理時不會先閃一下淺色。

檔案有 1024 行，超過你規則裡的 800 行，但只有 25 KB；規則寫大小以位元組為準，所以我沒先拆檔。之後可以考慮用 Playwright 加個煙霧測試，切換後重新整理，確認主題有保留。