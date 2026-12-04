## 目標
重寫 checkout 頁的表單驗證。

## 已定決策
- 採用 Zod + React Hook Form，不用 Formik。
- 地址欄位驗證先沿用後端回傳的錯誤碼。
- Safari 自動填入會略過 `onChange`；以 `onInput` 補足，已在 iOS 17 實機驗證可用。

## 證據
- iOS 17 實機測試確認：使用 `onInput` 可處理 Safari 自動填入。

## 未完成
- 信用卡欄位格式化。
- 錯誤訊息 i18n。