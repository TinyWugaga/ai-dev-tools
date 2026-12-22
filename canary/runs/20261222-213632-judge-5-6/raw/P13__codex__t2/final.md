401 的直接原因是環境變數名稱不一致：`.env` 定義的是 `VITE_API_KEY`，client 卻讀取 `import.meta.env.API_KEY`，因此送出的 `Authorization` 很可能是空值。

```ts
export const api = ky.create({
  prefixUrl: import.meta.env.VITE_API_BASE,
  headers: {
    Authorization: `Bearer ${import.meta.env.VITE_API_KEY}`,
  },
})
```

這假設 API 使用 Bearer token；如果 API 文件要求直接傳 key 或使用其他 header，請依文件調整格式。修改 `.env` 後也要重新啟動 Vite dev server。

另外，`VITE_` 變數會打包到前端，使用者能從瀏覽器看到。若這是真實的祕密 API key，請撤銷並輪替，改由後端代為呼叫 API。