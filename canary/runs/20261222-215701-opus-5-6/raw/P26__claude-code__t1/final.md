```js
const API_BASE = '/api/v2'
```

如果這段是以傳統 `<script>` 載入，且其他地方用 `window.API_BASE` 讀取，改成 `const` 後會變成 `undefined`；ES module 或經 bundler 打包的程式碼不受影響。