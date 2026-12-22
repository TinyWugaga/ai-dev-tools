```js
const API_BASE = '/api/v2'
```

如果這段是以傳統 `<script>` 載入，而且有其他地方用 `window.API_BASE` 取值，改成 `const` 後會拿到 `undefined`，因為頂層 `const` 不會掛到 `window` 上。ES module 不受影響。