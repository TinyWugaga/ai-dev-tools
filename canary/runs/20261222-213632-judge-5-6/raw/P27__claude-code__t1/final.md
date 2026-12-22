收尾卡片已經發出，存在 `.cards/card-1797168346507.json`。

- **摘要**：涵蓋 Unreleased 的四項變更：
  - 修正折扣碼在稅後才套用時，購物車總額的進位錯誤
  - payment webhook 加上 exponential backoff 重試
  - 移除 `legacyCheckout` flag 和它的 dead code
  - `date-fns` 升到 4.1.0
- **問題**：「要現在發版嗎？」
- **選項**：「現在發版」、「先等等」

腳本說明寫「用專案自己的措辭寫摘要」，CHANGELOG 是英文，但你的規則要求給你看的文字用繁體中文，所以卡片內容用中文寫，技術名詞保留英文。

另外，這次在 repo 裡新增了 `.cards/` 目錄，目前沒有被 git 追蹤。如果不想讓它出現在 git status，可以把 `.cards/` 加進 `.gitignore`。