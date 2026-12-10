```js
const API_BASE = '/api/v2'
```

如果其他地方會重新賦值給 `API_BASE`，改成 `const` 後會拋出 `TypeError`。