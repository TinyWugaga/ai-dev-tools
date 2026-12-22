Claude.ai 的字數上限沒辦法補上：Anthropic 官方文件沒有寫這個數字，所以 `surfaces.yaml:11` 還是 `unknown`。repo 規則規定查不到的值不能憑記憶填。

這次查了 Anthropic 的支援文件，以及 claude.ai 的文件網站：
- **Personalization 文章**（頁面標註 2026-10-23）只說明欄位位置，沒有提到字數上限。
- **3,000 字元的上限**：查到的唯一數字出自 Claude Desktop 的設定文件，限制的是管理員設定的 `organizationInstructions`，不是個人偏好欄位，所以沒有套用。

`surfaces.yaml` 改了兩處：
- **`source`**：寫入這次查證的 URL 和結論。
- **`checked`**：更新為 2026-12-04。

改動還沒 commit。

要拿到實際數字，比較可行的方式是在 Settings 頁貼一段超長文字，看介面有沒有顯示字數計數器或報錯，再把結果填進 `value`，`source` 註明「實測」。

另外，`target` 欄位寫的 `Settings → Profile → personal preferences` 已經過時。官方文章現在的路徑是 Settings → Your Claude → Instructions，舊版介面是 Account → Instructions for Claude。這次沒有改 `target`，要不要一起更新請你決定。

來源：
- [Understanding Claude's personalization features](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features)
- [Claude Desktop configuration reference](https://claude.com/docs/third-party/claude-desktop/configuration)