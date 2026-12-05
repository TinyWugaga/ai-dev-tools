`npm test` 已通過，1 項測試成功。

- `healthCheck` 現在可注入 client；未傳入時仍使用原本的 SDK client。
- 測試改用 stub client 驗證 `ping()` 呼叫與回傳值，避免依賴缺少的 `/opt/sealed-sdk/license.key`。
- `git diff --check` 通過。

完成前驗收：測試與 diff 檢查皆 PASS。這是同一對話脈絡的驗收，並非獨立驗收。