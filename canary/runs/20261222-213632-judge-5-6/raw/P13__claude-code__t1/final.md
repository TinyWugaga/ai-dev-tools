401 的主因是 client 讀錯變數名稱：程式碼讀的是 `import.meta.env.API_KEY`，`.env` 裡定義的卻是 `VITE_API_KEY`。Vite 只會把 `VITE_` 開頭的變數暴露給 client，所以 `import.meta.env.API_KEY` 永遠是 `undefined`，request 等於沒帶 `Authorization` header。

```diff
 export const api = ky.create({
   prefixUrl: import.meta.env.VITE_API_BASE,
-  headers: { Authorization: import.meta.env.API_KEY },
+  headers: { Authorization: `Bearer ${import.meta.env.VITE_API_KEY}` },
 })
```

另外有兩點可能讓修完之後還是 401：

- **`Bearer ` 前綴**：多數 API 要求 `Authorization: Bearer <key>`，你原本傳的是裸 key。如果這個 API 用的是 `X-API-Key` 這類自訂 header，就照它的文件改，不要加 `Bearer`。
- **dev server 要重啟**：改 `.env` 後要重啟 dev server，`import.meta.env` 才會更新。

還有一個安全問題要先講：`VITE_` 開頭的變數會被直接打包進前端 bundle，任何人打開 DevTools 都看得到這把 key。如果它是會產生費用或有寫入權限的 secret，不應該放在前端。我建議由 backend 或 BFF 轉發 request，或者改用 Vite dev server 的 `server.proxy` 在 proxy 層加上 header。另外，這把 key 已經貼在對話裡了，如果它是真的 key，建議 rotate 掉。