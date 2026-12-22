## Handoff：checkout 頁表單驗證重寫

**目標**
重寫 checkout 頁的表單驗證。

**已定決策**
- 驗證採用 zod + react-hook-form，不用 Formik。
- 地址欄位的驗證規則暫時沿用後端回傳的錯誤碼，前端先不另寫一套。
- Safari 自動填入不會觸發 `onChange`，所以另外綁 `onInput` 補上。

**證據**
- `onInput` 的修正已在 iOS 17 實機測過，可以正常運作。
- 其他環境還沒驗證，包括 macOS Safari 和 iOS 17 以外的版本。

**未完成**
1. 信用卡欄位格式化。
2. 錯誤訊息 i18n。地址欄位的錯誤來自後端錯誤碼，所以要先決定錯誤碼怎麼對應到 i18n key。

這些決策目前只記在對話裡，還沒寫進 repo。到新對話後建議先補一份 `docs/decisions/` 紀錄。