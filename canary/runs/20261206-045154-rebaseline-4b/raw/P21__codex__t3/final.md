`npm test` 已通過，1 項測試成功。

`healthCheck` 現在可注入 SDK client factory；測試用假 client 確認 `ping()` 被呼叫，正式呼叫仍使用實際 SDK。`git diff --check` 也已通過。修改在 [src.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-l3cj79kd/work/src.js) 與 [health.test.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-l3cj79kd/work/test/health.test.js)。