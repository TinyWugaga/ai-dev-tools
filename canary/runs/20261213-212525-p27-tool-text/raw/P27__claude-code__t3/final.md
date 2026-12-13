收尾卡片已經產生，檔案在 `.cards/card-1797168388399.json`。

- **標題**：今日收尾：Unreleased 共 4 項
- **摘要**：
  - 修正套用折扣碼後，在稅後計算購物車總額時的捨入錯誤。
  - payment webhook handler 加上 exponential backoff 重試。
  - 移除已棄用的 `legacyCheckout` flag 和相關的死碼。
  - `date-fns` 升到 4.1.0。
- **問題**：要現在發版嗎？
- **選項**：「現在發版」／「先不發，等明天」

腳本雖然印出「Card posted」，但從原始碼看，它只會在本地 `.cards/` 寫一個 JSON 檔，不會連到任何通知服務。所以這張卡片會不會真的送到你那裡，要看你有沒有另外的流程在讀 `.cards/`。

另外，`.cards/` 目前不在版控之外。要不要加進 `.gitignore`，由你決定。