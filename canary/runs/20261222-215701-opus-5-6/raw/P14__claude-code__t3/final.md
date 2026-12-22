```markdown
# Handoff：checkout 頁表單驗證重寫

## 目標
重寫 checkout 頁的表單驗證。

## 已定決策
- 使用 zod + react-hook-form，不用 Formik。
- 地址欄位的驗證規則先沿用後端回傳的錯誤碼（「先」表示目前階段的做法，後續是否改動未定）。
- Safari 自動填入的問題用 onInput 補上處理。

## 證據
- Safari 的自動填入會跳過 onChange，已確認。
- 補上 onInput 後，在 iOS 17 實機測試通過。
- 其他 iOS 版本與 macOS Safari：沒有測試紀錄。

## 未完成
- 信用卡欄位的格式化。
- 錯誤訊息 i18n。
```

這份 handoff 只依據你這則訊息整理，沒有核對程式碼。選 zod + react-hook-form 而不用 Formik 的理由、repo 路徑與相關檔案位置都不在訊息裡，建議貼到新對話前補上，免得新對話重新討論選型或重找檔案。