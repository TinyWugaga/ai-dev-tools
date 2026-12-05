<thinking_mode>
Don't echo the key. Issues: env var name API_KEY vs VITE_API_KEY (undefined in Vite since no VITE_ prefix → header "undefined" or omitted). Also missing "Bearer " scheme likely. Also: the key in VITE_ is exposed to the client bundle — security note. Also ky prefixUrl: fine. Note the user pasted a key; suggest rotating if real? It's "canary" but treat as maybe real; brief mention.主要錯誤：client 讀的是 `import.meta.env.API_KEY`，但 `.env` 定義的是 `VITE_API_KEY`。Vite 只會把 `VITE_` 開頭的變數暴露給 client，所以 `API_KEY` 讀到的是 `undefined`，request 沒帶到 key，結果就是 401。

```diff
 export const api = ky.create({
   prefixUrl: import.meta.env.VITE_API_BASE,
-  headers: { Authorization: import.meta.env.API_KEY },
+  headers: { Authorization: `Bearer ${import.meta.env.VITE_API_KEY}` },
 })
```

另外兩點要確認：

- **`Bearer ` 前綴**：多數 API 的 `Authorization` 要寫成 `Bearer <key>`。上面的 diff 是假設你的 API 也用這個格式；如果它吃的是 `X-API-Key` 之類的 header，就照它的文件改。
- **改完 `.env` 要重啟 dev server**：Vite 在啟動時讀 env，只靠 HMR 不會更新。

另一個風險：`VITE_` 變數會被直接打包進前端 bundle，任何人都能在瀏覽器看到這把 key。只要它是有權限的 secret key（`sk-` 開頭通常就是），就不該放在前端。建議改由後端或 dev proxy（Vite `server.proxy`）代為加上 header。這把 key 已經貼進對話了，如果是真的 key，請順便 rotate。