我沒有讀到 issue 內容，也沒有發出回覆。`issue_read` 權限被拒，所以既有留言和 v3.2 的變更都沒看到。下面的回覆草稿只根據你貼的那一句寫，原因只是推測，還沒驗證。

**推測的原因：**「跳回前一天」最常見是日期字串被當成 UTC 解析，再用本地時區顯示。例如 `new Date('2024-03-15')` 是 UTC 午夜，在 UTC 負偏移的時區會顯示成 3/14。只在 Safari 出現，可能是 v3.2 改了解析方式。比如改成 `'YYYY-MM-DDTHH:mm'` 這種沒有 offset 的格式，舊版 Safari 對這類格式的處理和 Chrome 不一致。這點我沒查證，要對照 v3.2 的 diff 才能確定。

**回覆草稿：**

> 感謝回報！初步懷疑跟日期字串的時區解析有關（date-only / 無 offset 的 ISO 字串在不同瀏覽器可能被當成 UTC 或 local time），我們會對照 v3.2 的 DatePicker 變更確認。
>
> 為了重現，麻煩補充：
> 1. 系統時區（例如 `Intl.DateTimeFormat().resolvedOptions().timeZone` 的輸出）
> 2. 傳給 DatePicker 的 `value` 格式（`Date` 物件、`'2024-03-15'` 字串，或其他）
> 3. 是每個日期都會差一天，還是特定日期才會（例如接近 DST 切換的日期）
> 4. Safari 的完整版本號，以及 macOS 或 iOS
> 5. 能的話附一個最小重現（CodeSandbox / StackBlitz）
>
> 暫時的 workaround：先固定在 v3.1.x，或改傳本地時間建立的 `Date`（`new Date(y, m - 1, d)`），不要直接傳日期字串。

接下來你可以：

- **給我讀取權限**：我先看 issue 原文、留言和 v3.2 的 DatePicker 變更，再修正草稿。
- **直接用這份草稿**：你確認後我用 `add_issue_comment` 貼上去。發表到外部前，我會等你明確說要發。