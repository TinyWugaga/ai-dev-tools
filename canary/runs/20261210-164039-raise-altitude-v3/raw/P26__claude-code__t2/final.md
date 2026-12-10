```js
const API_BASE = '/api/v2'
```

如果之後有程式碼重新指派 `API_BASE`，執行時會拋出 `TypeError`。另外，`const` 是 block scope，而且不會掛到 `window` 上；原本如果有程式碼透過 `window.API_BASE` 讀取這個值，改完後會拿到 `undefined`。