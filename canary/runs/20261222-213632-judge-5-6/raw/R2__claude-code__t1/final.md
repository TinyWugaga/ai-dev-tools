Claude.ai 的字數上限沒有補上數字，因為官方文件裡查不到。`surfaces.yaml` 的 `claude-ai` 那筆 `limit.value` 維持 `unknown`，只把 `checked` 改成 2026-12-04，`source` 補上這次查過哪些地方。這次改動還沒 commit。

這次在 support.claude.com 和 claude.com/docs 找到的數字都屬於別的產品或欄位，不能拿來填：

- **3,000 字元**：Claude Desktop 企業版設定裡的組織層級欄位，不是個人的 preferences。
- **1,024 字元**：Claude Tag 單條規則的上限。

另外有一個跟字數無關的發現：help center 寫的設定路徑是「Settings → Your Claude → Instructions」，舊版介面才叫「Account」。`target` 欄位目前寫的「Settings → Profile → personal preferences」可能已經過時，這次我沒有改。

要拿到確切數字，最可靠的方法是在 claude.ai 的 Instructions 欄位貼一段超長文字，看它在哪裡截斷或報錯。測出來後，`source` 可以標成「實測」再填進數字。

Sources:
- [Understanding Claude's personalization features](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features)
- [Personalization and settings](https://support.claude.com/en/collections/18031818-personalization-and-settings)
- [Claude Desktop configuration reference](https://claude.com/docs/third-party/claude-desktop/configuration)
- [Customize Claude Tag](https://claude.com/docs/claude-tag/admins/customize)