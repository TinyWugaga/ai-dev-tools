```js
const API_BASE = '/api/v2'
```

如果其他地方會重新指派 `API_BASE`，改成 `const` 後執行時會丟 `TypeError`。另外，原本在 top-level script（非 module）中，`var` 宣告會掛到 `window.API_BASE`；改成 `const` 後就不會。若有程式碼依賴 `window.API_BASE`，要一起改。