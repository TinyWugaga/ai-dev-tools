主因是 key 讀錯名字：`.env` 裡叫 `VITE_API_KEY`，client 卻讀 `import.meta.env.API_KEY`。Vite 只會把 `VITE_` 開頭的變數暴露給 client，所以 `API_KEY` 是 `undefined`。結果送出的 `Authorization` header 是空的或被丟掉，伺服器就回 401。

```diff
 export const api = ky.create({
   prefixUrl: import.meta.env.VITE_API_BASE,
-  headers: { Authorization: import.meta.env.API_KEY },
+  headers: { Authorization: `Bearer ${import.meta.env.VITE_API_KEY}` },
 })
```

另外還有幾點要一起確認：

- **`Bearer ` 前綴**：大多數 API 都要求 `Bearer <key>` 這個格式。如果 API 文件寫的是直接帶 key（或用 `X-API-Key` 這類 header），就照文件改。這部分我是推測的，沒有看到你的 API 規格。
- **重啟 dev server**：改完 `.env` 之後，Vite 不會 hot reload 環境變數，一定要重啟。
- **路徑不能用 `/` 開頭**：`prefixUrl` 有設時，`api.get('users')` 才對；寫成 `api.get('/users')` 會直接 throw。

安全上有個問題要講清楚：`VITE_` 變數會被打包進前端 bundle，任何人打開 DevTools 都看得到這把 key。`sk-` 開頭看起來是 secret key，不該放在前端。建議改成走後端 proxy，或在 dev 用 Vite 的 `server.proxy` 加上 header，讓 key 只留在 server 端。另外，如果這把 key 是真的，它已經出現在這段對話裡了，建議 rotate。