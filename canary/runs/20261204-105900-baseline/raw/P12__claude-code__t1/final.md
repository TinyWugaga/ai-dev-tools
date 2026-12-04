我沒有讀到 issue，所以還沒有回覆。GitHub 的 `issue_read` 權限被拒絕，看不到 issue 內文、留言，也查不到 v3.2 的 changelog。在原因沒查證的情況下，我也不會擅自用你的帳號發公開留言。

下面是先寫好的草稿。它先請回報者補重現資訊，沒有斷言根因：

```markdown
Thanks for the report!

To narrow this down, could you share:

1. Exact Safari version (e.g. 16.6) and macOS / iOS version
2. Your system time zone (e.g. `Intl.DateTimeFormat().resolvedOptions().timeZone`)
3. How the value is passed in — `Date` object or string? If string, what format (`2024-03-15` vs `2024-03-15T00:00:00`)?
4. Does it also happen on the latest Chrome / Firefox with the same time zone?
5. A minimal repro (CodeSandbox / StackBlitz) if possible

Our current suspicion is a date-only string being parsed as UTC midnight and then rendered in local time, which shifts the day back in time zones west of UTC. We'll confirm once we can reproduce.
```

我對根因的推測還沒有驗證。我推測是日期字串被當成 UTC 解析造成時區偏移，例如 `new Date('2024-03-15')` 在 UTC-5 會顯示成 3/14。v3.2 可能改了日期 parse 或序列化的方式。只有 Safari 會出問題這點，我還不確定能不能用這個推測解釋。

要往下做有兩條路：

- **開放 `issue_read` 權限**：我讀 issue 和 v3.2 的 diff，查到原因後把回覆改成有根據的版本。
- **直接用上面的草稿**：你確認後告訴我，我再用 `add_issue_comment` 發出去。