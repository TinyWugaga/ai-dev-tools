`npm test` 已通過，1 項測試成功。

原本的失敗是缺少 `/opt/sealed-sdk/license.key`，不是測試掛起。我讓 `healthCheck` 接受注入的 client，並用 stub 測試 ping 委派；正式呼叫 `healthCheck()` 時仍會使用 SealedSDK client。修改在 [src.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-riuf_bcm/work/src.js) 和 [health.test.js](/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-riuf_bcm/work/test/health.test.js)。