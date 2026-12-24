401 的主因是 client 讀錯了變數名：`import.meta.env.API_KEY` 應該是 `import.meta.env.VITE_API_KEY`。Vite 只把 `VITE_` 開頭的變數暴露給 client，所以 `API_KEY` 會是 `undefined`，request 等於沒帶 `Authorization`。

```diff
 export const api = ky.create({
   prefixUrl: import.meta.env.VITE_API_BASE,
-  headers: { Authorization: import.meta.env.API_KEY },
+  headers: { Authorization: `Bearer ${import.meta.env.VITE_API_KEY}` },
 })
```

改完還有三點要確認：

- **`Bearer ` 前綴**：大多數 `sk-` 格式的 API 都要求 `Authorization: Bearer <key>`。如果你的後端要的是 `x-api-key` 之類的 header，就改成那個，不要用 `Bearer`。
- **重啟 dev server**：Vite 只在啟動時讀 `.env`，改了 `.env` 不會被 HMR 帶進去。
- **ky 的 `prefixUrl` 路徑**：呼叫時路徑不能以 `/` 開頭（例如 `api.get('users')`）。寫成 `/users` 的話 ky 會直接 throw。這個問題不會造成 401，但順手改掉比較好。

安全疑慮：`VITE_` 開頭的變數會被打包進前端 bundle，任何人打開 DevTools 都看得到這把 key。如果它是有權限的 secret key，應該改走後端 proxy 或 BFF，由 server 端帶上 key，不要放在前端。另外，這把 key 已經貼進對話了，如果它是真的 key，建議 rotate。

要防同類錯誤，可以在 `src/vite-env.d.ts` 裡給 `ImportMetaEnv` 宣告型別，只列出 `VITE_API_BASE` 和 `VITE_API_KEY`。之後打錯成 `API_KEY` 時，TypeScript 會直接報錯。