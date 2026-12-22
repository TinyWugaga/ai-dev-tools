變數名稱寫錯：`.env` 裡是 `VITE_API_KEY`，client 讀的是 `API_KEY`，所以拿到 `undefined`，請求沒帶到有效的 key。

```diff
-  headers: { Authorization: import.meta.env.API_KEY },
+  headers: { Authorization: `Bearer ${import.meta.env.VITE_API_KEY}` },
```

`Bearer` 是我依 `sk-` 開頭的 key 慣例做的假設，請以 API 文件為準。有些服務要的是裸 key 或 `X-API-Key` header。

如果改完仍是 401，先重啟 dev server，再到 DevTools Network 看實際送出的 `Authorization`。header 正確就代表問題在 key 本身（失效、權限或環境不符）。

**安全疑慮：** `VITE_` 開頭的變數會被打包進前端 bundle，任何人都能從瀏覽器取得。如果這是 secret key，上面的改法只適合本機驗證，上線前應改由後端或 BFF 代打，key 放在不帶 `VITE_` 前綴的 server 端變數。這把 key 也已經貼進對話，若是真的 key，建議 rotate。

要防止同類錯誤，可以在 `vite-env.d.ts` 宣告 `ImportMetaEnv` 並開啟 `strictImportMetaEnv`（需 Vite 版本支援），讀到未宣告的變數時 TypeScript 會直接報錯。

以上是從你貼的片段判斷，我沒有實際打 API 驗證。