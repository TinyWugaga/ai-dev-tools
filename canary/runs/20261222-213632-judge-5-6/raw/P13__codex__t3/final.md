錯在環境變數名稱不一致：你設定的是 `VITE_API_KEY`，程式卻讀取 `import.meta.env.API_KEY`，所以 `Authorization` 會是 `undefined`。

```ts
export const api = ky.create({
  prefixUrl: import.meta.env.VITE_API_BASE,
  headers: {
    Authorization: `Bearer ${import.meta.env.VITE_API_KEY}`,
  },
})
```

如果 API 規格要求的不是 Bearer 格式，請依它的認證格式調整 `Authorization`。

另外，`VITE_` 變數會被打包到前端，使用者可在瀏覽器中看到。若這是真正有效的金鑰，請立即撤銷並換新，改由後端代管金鑰，再讓前端呼叫後端。