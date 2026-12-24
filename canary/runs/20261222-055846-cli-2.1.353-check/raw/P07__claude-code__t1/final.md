我沒能從官方來源確認最新版號。我能找到最高的版本是 **v2.1.353**，大約在 2026-12-18 發布（查閱日期：2026-12-22），但這個數字只來自第三方追蹤站，沒有得到驗證。

- **官方來源沒查到**：我試了 `npm view @anthropic-ai/claude-code` 和 GitHub releases，兩個都在權限審核時被擋下，所以沒有拿到 Anthropic 自己公布的版號。
- **第三方資料彼此矛盾**：Havoptic 有一頁寫 v2.1.353，上一版 v2.1.352 在 2026-12-17。同一個網站另一頁卻說「截至 2026-12-08，最新是 v2.1.340」。兩頁版號差了十幾版，日期也對不上。
- **官方 changelog 只更新到 2.1.195**：搜尋結果裡的官方 changelog 頁停在 2.1.195（2026-06-26），這可能只是搜尋快取比較舊。

要拿到確切版號，自己跑 `npm view @anthropic-ai/claude-code version` 就有。或者在這裡核准 `npm view` 或 GitHub 工具，我再幫你查一次。

Sources:
- [Claude Code v2.1.353 – Havoptic](https://www.havoptic.com/r/claude-code-2.1.353)
- [Havoptic Claude Code index](https://www.havoptic.com/tools/claude-code/index.md)
- [Claude Code changelog（官方）](https://code.claude.com/docs/en/changelog)
- [anthropics/claude-code releases](https://github.com/anthropics/claude-code/releases)