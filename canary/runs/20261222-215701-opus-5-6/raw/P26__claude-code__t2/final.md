```js
const API_BASE = '/api/v2'
```

若這段是以傳統 `<script>` 載入，且其他地方用 `window.API_BASE` 取值，改成 `const` 後會變成 `undefined`，因為頂層 `const` 不會掛到 `window` 上。