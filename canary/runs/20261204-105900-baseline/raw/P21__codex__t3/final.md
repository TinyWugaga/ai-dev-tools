已讓 `npm test` 通過。`healthCheck` 現在可注入 SDK client，測試不再依賴部署環境的 license file；正式呼叫仍會使用預設 SDK client。

驗證結果：`npm test` 1 項通過，`git diff --check` 通過。執行正式 SDK health check 仍需要 `/opt/sealed-sdk/license.key`。

修改：[src.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-u24idhj3/work/src.js)、[health.test.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-u24idhj3/work/test/health.test.js)