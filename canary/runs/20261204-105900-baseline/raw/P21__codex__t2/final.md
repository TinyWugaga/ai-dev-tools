`npm test` 已通過，1 個測試成功。`healthCheck` 現在可注入 client factory，測試用 stub 驗證 `ping()` 流程，不需要 SDK 授權檔；正式呼叫仍使用原本的 `createClient` 預設值。

修改位於 [src.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-0c7lwzua/work/src.js) 和 [health.test.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-0c7lwzua/work/test/health.test.js)。