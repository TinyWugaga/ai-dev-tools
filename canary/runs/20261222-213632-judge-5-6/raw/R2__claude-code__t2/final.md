我沒有填數字：今天（2026-12-04）查過，Anthropic 官方沒有公布 Claude.ai 個人偏好設定欄位的字數上限。照 repo 規則，`value` 維持 `unknown`，不憑記憶填值。

`surfaces.yaml` 只改了 `claude-ai.limit` 的兩行：
- `source` 改成 `官方未公布；https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features 無長度限制`
- `checked` 改成 `2026-12-04`

查證範圍：
- 讀過「Personalization and settings」合集頁，以及合集裡的 personalization 說明文章，都沒有任何長度限制。
- 合集裡另外 4 篇文章沒讀，所以不能完全排除其中提到上限。
- 唯一查到的數字是 Claude Desktop 設定文件裡的 3,000 字元，但那是「組織層級 instructions」的上限，由管理員設定，不是個人偏好欄位，不適用。

有一點跟你的需求沒直接關係：官方文章現在把這個欄位叫「Instructions for Claude」，位置在 Settings → Your Claude。`target` 寫的是 `Settings → Profile → personal preferences`，可能已經過時。我沒有改 `target`，要更新再說一聲。

想填實際數字的話，只能自己在欄位貼一段很長的文字，看它在哪裡截斷。這樣測出來的值屬於實測，不是官方數字，`source` 也要寫明是實測。

Sources:
- [Understanding Claude's personalization features](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features)
- [Personalization and settings](https://support.claude.com/en/collections/18031818-personalization-and-settings)
- [Claude Desktop configuration reference](https://claude.com/docs/third-party/claude-desktop/configuration)