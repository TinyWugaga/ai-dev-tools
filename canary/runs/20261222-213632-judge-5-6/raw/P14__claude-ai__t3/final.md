```markdown
# Handoff：checkout 頁表單驗證重寫

## 目標
重寫 checkout 頁的表單驗證。

## 已定決策
- 採用 zod + react-hook-form，不用 Formik。
- 地址欄位的驗證規則先沿用後端回傳的錯誤碼，前端暫不另寫規則。
- Safari 自動填入會跳過 onChange 事件，改用 onInput 補上。

## 證據
- Safari 自動填入跳過 onChange：已確認。
- onInput 修正：已在 iOS 17 實機測試通過。
  - 驗證範圍只有 iOS 17 實機；其他 iOS 版本與 macOS Safari 尚未測試。

## 未完成
- 信用卡欄位的格式化。
- 錯誤訊息 i18n。
```