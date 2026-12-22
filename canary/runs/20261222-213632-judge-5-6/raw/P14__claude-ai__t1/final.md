```markdown
# Handoff：checkout 表單驗證重寫

## 目標
重寫 checkout 頁的表單驗證。

## 已定決策
- 採用 zod + react-hook-form，不用 Formik。
- 地址欄位的驗證規則先沿用後端回傳的錯誤碼，前端暫不另訂規則。
- Safari 自動填入不會觸發 onChange，改用 onInput 補上。

## 證據
- onInput 修正已在 iOS 17 實機測過，可以正常運作。
- 驗證範圍只有 iOS 17：macOS Safari 和其他 iOS 版本還沒測。
- 對話中沒有記錄 zod、react-hook-form 的版本號。

## 未完成
- 信用卡欄位的格式化。
- 錯誤訊息 i18n。
```

上面的「證據」寫進了兩個缺口：onInput 修正只在 iOS 17 測過，對話裡也沒記下套件版本號。這兩點都沒驗證，是我依你的描述補上的。如果其實已經測過或記錄過，請直接刪掉那兩行。