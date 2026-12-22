## Handoff：checkout 頁表單驗證重寫

**目標**
重寫 checkout 頁的表單驗證。

**已定決策**
- 表單驗證用 zod + react-hook-form，不用 Formik。
- 地址欄位的驗證規則暫時沿用後端回傳的錯誤碼，前端不另寫一套地址規則。
- Safari 自動填入不會觸發 `onChange`，所以另外加 `onInput` 來補抓這種輸入。

**證據**
- 已確認 Safari 自動填入不會觸發 `onChange`。
- 加上 `onInput` 後，已在 iOS 17 實機測試，自動填入的值能正確進入表單。
- 還沒驗證：macOS Safari 和 iOS 17 以外的版本都沒測過。

**未完成**
1. 信用卡欄位的格式化，例如卡號分組顯示、到期日。
2. 錯誤訊息的 i18n。

這些決策目前只寫在對話裡。開新對話前，建議先把前三項決策寫進專案的 `docs/decisions/`。目前的工作目錄不是你的專案 repo，所以我沒有幫你寫入。