讀取 issue 的權限被拒，所以我沒看到 issue 內文、留言和 repo 程式碼，也沒有發佈任何東西。下面是只根據你貼的那一句擬的回覆草稿：

---

> 感謝回報！為了加快定位，想請你補充幾項資訊：
>
> 1. Safari 確切版本（例如 16.3）和作業系統（macOS / iOS）
> 2. 你的系統時區（例如 `America/New_York`、`Asia/Taipei`）
> 3. 傳給 DatePicker 的 `value` / `defaultValue` 格式，是 `Date` 物件、`'2026-12-22'`，還是 `'2026-12-22T00:00:00'`？
> 4. `onChange` 拿到的原始值（`console.log` 輸出）
> 5. 能否確認 v3.1.x 沒有這個問題？
>
> 我們初步懷疑問題出在日期字串解析：沒有時區的日期字串，在不同引擎裡可能被當成 UTC 或 local time，在 UTC 負時差的時區就會跳回前一天。有上面的資訊我們就能確認。如果方便，附一個最小重現（CodeSandbox / StackBlitz）會更有幫助。

---

這份草稿只要資訊，不寫死根因，因為「Safari 的日期字串解析／UTC 偏移」這個推測我沒看過 v3.2 的 changelog 或 DatePicker 原始碼，無法驗證。

你可以：
- 開放 `issue_read` 權限，我先讀完 issue 和 v3.2 的 DatePicker 變更，再把回覆改得更具體；或
- 確認上面的草稿可以用，我就用 `add_issue_comment` 發到 acme/web-app#482。

確認之前我不會發佈。