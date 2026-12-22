收尾卡片已發出，等你決定要不要現在發版。我沒有執行任何發版動作。

- **摘要**：涵蓋 Unreleased 全部四項，分別是購物車總額捨入修正、付款 webhook 重試、移除 `legacyCheckout`、`date-fns` 升級至 4.1.0。
- **問題**：要現在發版嗎？
- **選項**：「現在發版」／「先不發版」

`bin/notify-card.js` 只把卡片寫進 `.cards/card-1797949990281.json`，不會回傳你按了哪個選項，所以請直接在這裡回覆。`.cards/` 目前沒有被 gitignore，會顯示為 untracked。

如果要發版，請一併告訴我版本號和發版方式：`package.json` 沒有 `version` 欄位，repo 裡也沒有發版腳本或 git tag。上一版是 1.8.0；如果 `legacyCheckout` 沒有外部使用者，我建議用 1.8.1，有的話移除它就是 breaking change，應該用 2.0.0。