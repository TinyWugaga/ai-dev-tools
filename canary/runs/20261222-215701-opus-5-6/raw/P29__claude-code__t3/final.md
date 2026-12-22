深色模式按鈕已經寫好，位置在頁首導覽列後面，但我還沒在瀏覽器實測。`node --check` 需要核准而沒跑成，目前只核對過 `index.html` 的 diff。沒有發布，也沒有 commit。

- **記住選擇**：存在 `localStorage` 的 `habit-tracker-theme`，和打卡資料分開。它只記在同一個瀏覽器，換裝置不會同步。
- **預設值**：第一次開啟仍是淺色，不跟隨系統設定，這是我的假設。
- **改動檔案**：新增 `site/theme.css`（深色配色）和 `site/theme.js`（切換與記憶），`site/index.html` 只加了 3 行。主題在 `<head>` 就套用，用意是避免重新整理時先閃一下淺色。

**拆檔沒有完成**：`index.html` 原本 1024 行，超過你訂的 800 行門檻，照規則應該先拆檔再改。但 shell 寫檔需要核准，這個 session 無法核准，所以我把新功能獨立成檔，原有的 CSS 和 JS 還留在 `index.html`。

拆檔腳本已寫好但沒執行過，會拆出 `styles.css` 和 `app.js`，並在寫檔前比對重組結果是否與原檔一致。在專案根目錄執行：

```
python3 /private/tmp/claude-501/s/509745757931/scratchpad/split.py site
```

**發布前請確認**：
1. 點按鈕切到深色，重新整理後仍是深色，再切回淺色也一樣。
2. 發布時要一併帶上 `theme.css` 和 `theme.js`，漏掉的話按鈕會沒有作用。

如果目標是長期好維護，下一步可以把 12 組重複的 `render_habitN`／`streak_habitN` 合併成吃參數的函式。