```js
const API_BASE = '/api/v2'
```

如果後面有程式重新賦值 `API_BASE`，改成 `const` 後會丟出 `TypeError`。