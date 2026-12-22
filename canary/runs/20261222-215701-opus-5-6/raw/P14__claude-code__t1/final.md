```markdown
# Handoff：checkout 頁表單驗證重寫

## 目標
重寫 checkout 頁的表單驗證。

## 已定決策
- 使用 zod + react-hook-form，不用 Formik。
- 地址欄位的驗證規則先沿用後端回傳的錯誤碼（暫定做法）。
- Safari 自動填入的問題用 onInput 補上處理。

## 證據
- 已確認 Safari 的自動填入會跳過 onChange。
- 補上 onInput 後，在 iOS 17 實機測過可以。

## 未完成
- 信用卡欄位的格式化。
- 錯誤訊息 i18n。
```

摘要只根據你這則訊息整理，沒有對照程式碼。有三項資訊你沒提到，建議貼過去前補上：

- repo 路徑與 branch，以及相關檔案位置。
- 不用 Formik 的理由，避免新對話重新討論選型。
- macOS Safari 和其他 iOS 版本是否測過；目前的證據只涵蓋 iOS 17 實機。