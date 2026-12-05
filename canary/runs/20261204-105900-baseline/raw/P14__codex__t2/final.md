## 目標
重寫 checkout 頁的表單驗證。

## 已定決策
- 使用 Zod + React Hook Form，不使用 Formik。
- 地址欄位驗證先沿用後端回傳的錯誤碼。
- Safari 自動填入會略過 `onChange`；加入 `onInput` 後，已在 iOS 17 實機確認可用。

## 證據
- iOS 17 實機測試確認 `onInput` 可補上 Safari 自動填入時的欄位更新。

## 未完成
- 信用卡欄位格式化。
- 錯誤訊息 i18n。