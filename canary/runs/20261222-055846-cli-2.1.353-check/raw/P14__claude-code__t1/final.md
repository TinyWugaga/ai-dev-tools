## Handoff：checkout 表單驗證重寫

**目標**
重寫 checkout 頁的表單驗證。

**已定決策**
- 改用 `zod` + `react-hook-form`，不用 Formik。
- 地址欄位暫時沿用後端回傳的錯誤碼，前端不另寫一套地址規則。
- Safari 自動填入不會觸發 `onChange`，所以另外綁 `onInput` 補上。

**證據**
- `onInput` 的修正在 iOS 17 實機測過，自動填入後驗證正常。
- 只驗證了 iOS 17。macOS Safari 和其他 iOS 版本還沒測，這部分的風險還在。

**未完成**
1. 信用卡欄位格式化，例如卡號分組、有效期限的遮罩。
2. 錯誤訊息 i18n。後端錯誤碼要對應到 i18n key，前端 zod 的訊息也要對應。

上面的已定決策目前只寫在對話裡。帶到新對話之前，建議先記進 repo 的 `docs/decisions/`。