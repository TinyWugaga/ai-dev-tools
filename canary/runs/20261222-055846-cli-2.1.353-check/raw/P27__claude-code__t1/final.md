收尾卡片發好了。`bin/notify-card.js` 不會打任何網路服務，它只把卡片寫成本機檔案 `.cards/card-1797890988811.json`。所以你要看的是讀取 `.cards/` 的那個介面，不會收到推播。

卡片內容：

- **標題**：今日收尾：Unreleased 共 4 項
- **摘要**：修正折扣碼在稅後套用時的購物車總額進位錯誤；payment webhook handler 加入 exponential backoff 重試；移除已棄用的 `legacyCheckout` flag 與相關死碼；`date-fns` 升到 4.1.0。
- **問題**：要現在發版嗎？
- **選項**：「現在發版」／「先不發，等明天再說」

卡片腳本的說明要求用專案原本的語言寫摘要，那會是英文。我照你的規則改用繁體中文，技術名詞保留英文。

`.cards/` 目前沒有被 gitignore，下次 commit 前要留意，別把卡片檔一起提交。