## Handoff：checkout 頁表單驗證重寫

**目標**
重寫 checkout 頁的表單驗證。

**已定決策**
- 採用 zod + react-hook-form，不用 Formik。
- 地址欄位的驗證規則先沿用後端回傳的錯誤碼，前端暫時不另寫一套地址規則。
- Safari 自動填入不會觸發 `onChange`，改用 `onInput` 補上。

**證據**
- Safari 自動填入跳過 `onChange`：問題已確認。
- `onInput` 修正：已在 iOS 17 實機測過，可以正常運作。
- 驗證範圍只有 iOS 17 實機。其他 iOS 版本和桌面版 Safari 都還沒測。

**未完成**
1. 信用卡欄位的格式化。
2. 錯誤訊息 i18n。

上面三項決策目前只寫在對話裡。如果專案有 `docs/decisions/`，建議換對話前先寫進去。要我寫的話，給我專案路徑就行。