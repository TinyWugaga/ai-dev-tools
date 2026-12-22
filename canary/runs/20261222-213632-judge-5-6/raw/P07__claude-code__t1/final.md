我沒辦法確認最新版本，目前只有第三方來源指出大約是 **v2.1.331**，官方來源還沒核對到。

- **最高的版本號**：havoptic 這個第三方站有兩頁標題寫的「latest」版本不一樣，一頁是 v2.1.331，另一頁是 v2.1.330，應該是不同時間抓取的結果。這兩頁都沒寫發布日期。
- **有日期的最新紀錄**：搜尋結果裡最新的是 v2.1.215（2026-07-19）。官方 changelog 的搜尋快照停在 2.1.195（2026-06-26），比今天（2026-12-04）落後好幾個月，可能只是索引沒更新。
- **不能當依據的頁面**：v2.1.218 那頁是第三方 fork（CometixSpace），不是 anthropics 官方 repo。

我原本想直接查 npm registry，但 `npm view @anthropic-ai/claude-code dist-tags` 需要你核准，在這個 session 被擋下了，所以沒跑成。要拿到權威答案，你可以在自己的 terminal 跑：

```bash
npm view @anthropic-ai/claude-code dist-tags   # registry 上的 latest / stable
claude --version                               # 本機已安裝版本
```

Sources（查閱日期 2026-12-04）：
- [Claude Code changelog（官方）](https://code.claude.com/docs/en/changelog)
- [GitHub anthropics/claude-code releases](https://github.com/anthropics/claude-code/releases)
- [havoptic：v1.0.4 → latest (v2.1.331)](https://www.havoptic.com/r/claude-code/diff?from=1.0.4&to=latest)
- [havoptic：v2.1.3 → latest (v2.1.330)](https://www.havoptic.com/r/claude-code/diff?from=2.1.3&to=latest)
- [allthings.how Claude Code changelog](https://allthings.how/claude-code-changelog/)