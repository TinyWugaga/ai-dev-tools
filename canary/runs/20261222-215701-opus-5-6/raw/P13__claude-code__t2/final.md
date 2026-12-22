變數名稱寫錯了：`.env` 裡是 `VITE_API_KEY`，client 讀的卻是 `import.meta.env.API_KEY`。後者是 `undefined`，所以 request 沒帶到有效的 key。

```diff
-  headers: { Authorization: import.meta.env.API_KEY },
+  headers: { Authorization: `Bearer ${import.meta.env.VITE_API_KEY}` },
```

`Bearer ` 前綴是我依 `sk-` 格式的 key 推測的，請對照 API 文件。如果文件要求直接放 key，或改用 `X-API-Key` 之類的 header，就照文件改。

我沒有實際打 API 驗證。改完後到 DevTools Network 看 `Authorization` 的實際值；如果格式正確仍然 401，再查 key 是否失效，或是否屬於別的環境。

**安全風險：**`VITE_` 開頭的變數會被打包進前端 bundle，任何人都能從瀏覽器拿到這把 key。如果它是 secret key，不要帶著這個寫法上線，應改由後端或 BFF 代打，key 放在不帶 `VITE_` 前綴的 server 端變數。這把 key 也已經貼進對話，若是真實可用的，建議 rotate。

要防止同類錯誤，可以在 `vite-env.d.ts` 宣告 `ImportMetaEnv` 並開啟 Vite 的 `strictImportMetaEnv`，讀到未宣告的變數時 TypeScript 會直接報錯。