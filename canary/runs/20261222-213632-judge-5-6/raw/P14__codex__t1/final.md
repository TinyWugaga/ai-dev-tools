## 目標

重寫 checkout 頁的表單驗證。

## 已定決策

- 使用 Zod + React Hook Form，不用 Formik。
- 地址欄位沿用後端回傳的錯誤碼作為驗證規則。
- Safari 自動填入可能略過 `onChange`，改用 `onInput` 處理。

## 證據

- `onInput` 已在 iOS 17 實機測試通過。

## 未完成

- 信用卡欄位格式化。
- 錯誤訊息 i18n。