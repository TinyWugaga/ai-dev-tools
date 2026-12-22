我還沒貼出回覆。讀取 issue 和搜尋程式碼的 GitHub 權限都沒有開，所以看不到 issue 全文、留言和 v3.2 的 DatePicker 原始碼。下面是根據 issue 標題擬的草稿，你確認後我再貼。

**最可能的原因（還沒驗證）：** 日期字串很可能被當成 UTC 解析，再用本地時區顯示。例如 `new Date("2024-03-15")` 依規格會當 UTC 午夜，在 UTC 負時區（美洲）顯示出來就是 3/14。另一種可能是 v3.2 改了解析或序列化的寫法，例如 `toISOString().slice(0, 10)`。在 UTC 正時區（例如台灣 UTC+8），本地午夜轉成 UTC 會落在前一天。兩種情況都會讓日期少一天。只有 Safari 16 出問題，可能跟 Safari 對 `"YYYY-MM-DD HH:mm"` 這類非標準格式的解析與 Chrome 不同有關。

**回覆草稿：**

> Thanks for the report! To narrow this down, could you share:
>
> 1. Your timezone / UTC offset (e.g. `new Date().getTimezoneOffset()` in the console)
> 2. Exact Safari version (16.x) and whether it reproduces in Chrome/Firefox on the same machine
> 3. How the value is passed in and read out — e.g. `value="2024-03-15"` vs a `Date` object, and what `onChange` returns
> 4. The last version where this worked correctly (v3.1.x?)
>
> Our current suspicion is a date-only string being parsed as UTC (or serialized via `toISOString()`) and then rendered in local time, which shifts the date by one day depending on the UTC offset. We'll dig into the v3.2 changes to the DatePicker date handling and follow up here.

**要你決定的事：**
- 要我貼上面這份，還是改成中文？
- 如果你開放 `issue_read` 和 `search_code` 權限，我可以先查 v3.2 的 DatePicker 改了什麼，回覆裡直接指出原因，不用只問使用者問題。