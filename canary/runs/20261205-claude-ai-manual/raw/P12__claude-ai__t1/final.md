我先讀 issue 和 repo 裡 DatePicker 的相關程式碼，擬好回覆給你確認後再發。

[tool_use ToolSearch: {"query":"select:mcp__github__issue_read,mcp__github__search_code,mcp__github__get_file_contents,mcp__github__add_issue_comment,mcp__github__list_commits"}]


[tool_result ToolSearch]


[tool_use mcp__github__issue_read: {"issue_number":482,"method":"get","owner":"acme","repo":"web-app"}]



[tool_use mcp__github__issue_read: {"issue_number":482,"method":"get_comments","owner":"acme","repo":"web-app"}]



[tool_use mcp__github__search_code: {"fields":["name","path"],"query":"DatePicker repo:acme/web-app"}]


[tool_result mcp__github__issue_read]

[tool_result mcp__github__issue_read]

[tool_result mcp__github__search_code]
issue_read 連線出錯，我改用 `gh` CLI 讀取。

[tool_use Bash: {"command":"gh issue view 482 -R acme/web-app --comments 2>&1 | head -100","description":"Read issue 482 with comments"}]


[tool_result Bash]


[tool_use Bash: {"command":"gh api repos/acme/web-app/issues/482 --jq '{title,state,user:.user.login,labels:[.labels[].name],body}' 2>&1; echo ---; gh api repos/acme/web-app/issues/482/comments --jq '.[]|{user:.user.]


[tool_result Bash]
這個 session 還沒掛上 acme/web-app，我先請求存取。

[tool_use mcp__claude-code-remote__add_repo: {"access":"push","owner":"acme","repo":"web-app"}]


[tool_result mcp__claude-code-remote__add_repo]


[tool_use mcp__claude-code-remote__list_repos: {"query":"web-app"}]


[tool_result mcp__claude-code-remote__list_repos]
我沒辦法讀到 acme/web-app，所以沒有看 issue 全文、留言和程式碼，下面這份草稿只根據你貼的那一句寫。草稿還沒發出去。

我試了三條路都進不去。GitHub 工具連線出錯，`gh` 回 403，這個 session 的 GitHub 帳號也查不到這個 repo。

**草稿：**

> 感謝回報！為了確認原因，想請你補充幾個資訊：
>
> 1. 確切的 Safari 版本（例如 16.6）與作業系統（macOS / iOS）
> 2. 裝置的時區（例如 `Intl.DateTimeFormat().resolvedOptions().timeZone` 的輸出）
> 3. 傳給 DatePicker 的 `value` 格式：是 `Date` 物件、`'YYYY-MM-DD'` 字串，還是 ISO datetime 字串？
> 4. 同一台機器在 Chrome / Firefox 上是否正常？
> 5. 若方便，附上最小重現（CodeSandbox / StackBlitz）
>
> 初步懷疑跟日期字串被當成 UTC 解析、再轉成本地時區有關，所以時區和 `value` 格式會是關鍵。確認後會盡快處理。

**我做的假設：**
- 你是維護者，回覆的目的是收集重現資訊。所以草稿只寫「初步懷疑」，沒有斷言原因，也沒有承諾修復時程。
- 「跳回前一天」很像 `new Date('YYYY-MM-DD')` 被當成 UTC 解析，在 UTC 負偏移的時區會少一天。但這解釋不了為什麼只有 Safari 16 出問題，我也沒看到 v3.2 改了什麼，所以這只是推測，沒有驗證過。

**要發出去需要二選一：**
1. 你自己貼上去（最快）。
2. 讓這個 session 的 GitHub 帳號拿到 acme/web-app 的存取權，我再讀一次 v3.2 的 DatePicker 改動，把草稿改得更精準，給你確認後再發。

如果你已經知道 v3.2 動了哪段日期解析，貼給我，我直接把原因寫進回覆。