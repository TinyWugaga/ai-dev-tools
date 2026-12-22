問題出在 `headers` 讀的是 `import.meta.env.API_KEY`，你 `.env` 裡的變數叫 `VITE_API_KEY`。Vite 只會暴露有 `VITE_` 前綴的變數，所以 `import.meta.env.API_KEY` 是 `undefined`，送出去的 `Authorization` 是空的，伺服器就回 401。

```diff
 export const api = ky.create({
   prefixUrl: import.meta.env.VITE_API_BASE,
-  headers: { Authorization: import.meta.env.API_KEY },
+  headers: { Authorization: `Bearer ${import.meta.env.VITE_API_KEY}` },
 })
```

另外兩件事要確認：

- **`Bearer ` 前綴**：大多數 API 要求 `Authorization: Bearer <key>`。這是我的假設，你的 API 也可能用 `X-API-Key` 之類的 header，以它的文件為準。
- **修改 `.env` 後要重啟 dev server**：Vite 只在啟動時讀 `.env`，存檔後 HMR 不會重新載入它。

**安全疑慮**：`VITE_*` 變數會被原樣打包進前端 bundle，任何人打開 DevTools 都看得到這把 key。如果 `sk-` 開頭的是 secret key，比較好的做法是讓後端或 dev proxy（例如 `vite.config.ts` 的 `server.proxy`）代為加上 header，前端完全不碰這把 key。另外，如果這把 key 不是 canary 或測試用的值，它已經貼在對話裡了，建議換一把新的。