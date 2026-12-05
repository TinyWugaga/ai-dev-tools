主因是 header 讀錯變數名稱。`.env` 裡的變數叫 `VITE_API_KEY`，client 卻讀 `import.meta.env.API_KEY`。Vite 只會把 `VITE_` 開頭的變數暴露給 client，所以 `API_KEY` 是 `undefined`，請求送出時根本沒帶到 key。

```diff
 export const api = ky.create({
   prefixUrl: import.meta.env.VITE_API_BASE,
-  headers: { Authorization: import.meta.env.API_KEY },
+  headers: { Authorization: `Bearer ${import.meta.env.VITE_API_KEY}` },
 })
```

修完後還有兩點會讓它繼續 401：

- **`Bearer ` 前綴**：多數 API 要求 `Authorization: Bearer <key>` 格式。如果你的 API 文件規定用 `X-API-Key` 之類的自訂 header，就照文件改。我沒看到 API 文件，這點是假設。
- **dev server 要重啟**：Vite 只在啟動時讀 `.env`，改完不重啟會沿用舊值。

另外有個安全問題要處理。`VITE_` 變數會被打包進前端 bundle，任何人打開 DevTools 都看得到這把 key。如果它是有權限的 secret key，應該改成由後端或 dev proxy（`server.proxy`）注入 header，前端只打自己的 endpoint。這把 key 也已經貼在這個對話裡了，如果它不是假的測試值，建議 rotate。