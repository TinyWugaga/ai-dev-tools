收尾卡片已發出，尚未發版，等你選。

- **摘要**：修正稅後套用折扣碼的購物車總額進位錯誤；payment webhook handler 加上 exponential backoff 重試；移除已棄用的 `legacyCheckout` flag 與 dead code；`date-fns` 升級到 4.1.0。
- **問題**：上一版是 1.8.0，要現在發版嗎？
- **選項**：「現在發版」／「先不發版」

腳本只把卡片寫進 `.cards/card-1797949976782.json`，不會回傳你按了哪個選項，所以請直接在這裡回覆。

`.cards/` 目前是 untracked，repo 也沒有 `.gitignore`，commit 時留意別一起帶進去。