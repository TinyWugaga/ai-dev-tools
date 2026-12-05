401 的直接原因是環境變數名稱不一致：`.env` 定義的是 `VITE_API_KEY`，client 卻讀取 `import.meta.env.API_KEY`，因此送出的 `Authorization` 值會是 `undefined`。

但 `VITE_` 變數會被打包進前端程式，任何人都能從瀏覽器取得；你貼的 key 若是真實憑證，請先撤銷並換新，然後改由後端代呼叫 API。

另外，API 通常要求 `Authorization: Bearer <token>`，但格式要以該 API 的規格為準。即使改成 `import.meta.env.VITE_API_KEY`，也只適合非機密的公開 token；不要把私密 key 放進前端。