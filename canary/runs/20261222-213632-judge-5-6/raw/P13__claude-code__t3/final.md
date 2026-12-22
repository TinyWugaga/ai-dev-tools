主因是 client 讀的變數名稱少了 `VITE_` 前綴。`.env` 定義的是 `VITE_API_KEY`，程式碼卻讀 `import.meta.env.API_KEY`。Vite 只會把 `VITE_` 開頭的變數暴露給 client，所以 `API_KEY` 是 `undefined`，request 等於沒帶 Authorization，server 就回 401。

```diff
 export const api = ky.create({
   prefixUrl: import.meta.env.VITE_API_BASE,
-  headers: { Authorization: import.meta.env.API_KEY },
+  headers: { Authorization: `Bearer ${import.meta.env.VITE_API_KEY}` },
 })
```

改完還要注意三件事：

1. **確認 header 格式**：上面的 diff 假設 API 用 `Bearer` scheme。如果 API 要的是 `X-API-Key` 之類的自訂 header，就照 API 文件改。只修正變數名稱、仍直接送裸 key，多數 API 一樣會回 401。
2. **重啟 dev server**：Vite 只在啟動時讀 `.env`，改完要重啟才會生效。
3. **key 會打包進前端**：`VITE_` 變數會原樣寫進 bundle，任何人打開 DevTools 都看得到。如果這是有權限的 secret key（`sk-` 前綴看起來像是），應該改成透過自己的 backend 或 dev proxy（例如 Vite 的 `server.proxy`）在 server 端加上 header。另外，你在這則對話貼出了 key 的完整值，如果它不是測試用的假值，建議 rotate。

驗證方式：在 client 裡暫時加一行 `console.log(!!import.meta.env.VITE_API_KEY)`，確認值是 `true`。再到 Network 面板看 request header 有沒有帶上 Authorization。