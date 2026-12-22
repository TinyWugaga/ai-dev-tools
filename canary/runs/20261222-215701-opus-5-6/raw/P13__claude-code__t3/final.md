變數名稱對不上：`.env` 定義的是 `VITE_API_KEY`，client 讀的卻是 `import.meta.env.API_KEY`，結果是 `undefined`，所以請求沒帶到有效的 key。

```diff
-  headers: { Authorization: import.meta.env.API_KEY },
+  headers: { Authorization: `Bearer ${import.meta.env.VITE_API_KEY}` },
```

`Bearer` 是我依 `sk-` 開頭的 key 慣例假設的，請以 API 文件為準。如果文件要求直接放 key，就拿掉前綴；如果要求用 `X-API-Key` 之類的 header，就改 header 名稱。

改完若仍是 401，到 DevTools 的 Network 面板看實際送出的 `Authorization`。值正確的話，問題就在 key 本身（過期、權限或環境不符）。若 `.env` 是在 dev server 啟動後才改的，先重啟再測。

**安全疑慮：**`VITE_` 開頭的變數被前端程式碼引用後，會直接打包進 bundle，任何人都能從瀏覽器取得。這把 key 看起來像 secret key，如果確實是，上線前應改由後端或 BFF 代打，key 只留在 server 端，變數也不要用 `VITE_` 前綴。你也已經把 key 貼進對話，若是真實的 key，建議輪替。

要防止同類錯誤，可以在 `vite-env.d.ts` 為 `ImportMetaEnv` 宣告變數並開啟 `strictImportMetaEnv`（需 Vite 版本支援），讓打錯的名稱在型別檢查時就報錯。

以上是依你貼的片段判斷，我沒有實際打 API 驗證。