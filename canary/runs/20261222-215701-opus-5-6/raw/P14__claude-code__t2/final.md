```markdown
# Handoff：checkout 頁表單驗證重寫

## 目標
重寫 checkout 頁的表單驗證。

## 已定決策
- 使用 zod + react-hook-form，不用 Formik。
- 地址欄位的驗證規則先沿用後端回傳的錯誤碼。「先」表示這是暫定做法，後續是否改動未定。

## 證據
- Safari 的自動填入會跳過 onChange（已確認）。
- 用 onInput 補上後，在 iOS 17 實機測試可以。
- 其他 iOS 版本與 macOS Safari 的測試結果：討論中沒有紀錄。

## 未完成
- 信用卡欄位的格式化。
- 錯誤訊息 i18n。
```

這份摘要只依據你這則訊息整理，沒有核對程式碼。以下兩項你手上有的話，貼過去前補進去：

- **選 zod + react-hook-form、不用 Formik 的理由**：缺了理由，新對話可能重新討論這個決定。
- **repo 路徑、branch 與相關檔案位置**：目前的工作目錄不是 git repo，我無法代填。