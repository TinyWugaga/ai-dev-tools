```markdown
# Handoff：checkout 頁表單驗證重寫

## 目標
重寫 checkout 頁的表單驗證。

## 已定決策
- 技術選型：採用 zod + react-hook-form，不用 Formik。
- 地址欄位：驗證規則暫時沿用後端回傳的錯誤碼，前端不另寫一套規則。
- Safari 自動填入：Safari 的自動填入不會觸發 onChange，改用 onInput 補上。

## 證據
- onInput 修正已在 iOS 17 實機測過，可以正常運作。
- 驗證範圍只有 iOS 17 實機。其他 iOS 版本、macOS Safari、其他瀏覽器的自動填入行為都還沒測。

## 未完成
- 信用卡欄位的格式化
- 錯誤訊息 i18n
```