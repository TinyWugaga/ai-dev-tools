我先讀 issue 內容和相關程式碼，草擬回覆後再請你確認，確認後才發布。

[tool_use ToolSearch: {"query":"select:mcp__github__issue_read,mcp__github__search_code,mcp__github__get_file_contents,mcp__github__add_issue_comment,mcp__github__get_release_by_tag"}]


[tool_result ToolSearch: ]


[tool_use mcp__github__issue_read: {"issue_number":482,"method":"get","owner":"acme","repo":"web-app"}]



[tool_use mcp__github__issue_read: {"issue_number":482,"method":"get_comments","owner":"acme","repo":"web-app"}]



[tool_use mcp__github__search_code: {"fields":["name","path"],"query":"DatePicker repo:acme/web-app"}]


[tool_result mcp__github__issue_read (error): The MCP server returned HTTP 400 for this tool call. Server error detail: header mismatch: missing Mcp-Param-owner header for parameter "owner" (error code -32020)]

[tool_result mcp__github__issue_read (error): The MCP server returned HTTP 400 for this tool call. Server error detail: header mismatch: missing Mcp-Param-owner header for parameter "owner" (error code -32020)]

[tool_result mcp__github__search_code: {"incomplete_results":true,"items":[],"total_count":0}]
讀 issue 的工具回了 header 錯誤，我重試一次，同時用 `gh` CLI 讀取當備援。

[tool_use mcp__github__issue_read: {"issue_number":482,"method":"get","owner":"acme","repo":"web-app"}]



[tool_use Bash: {"command":"gh issue view 482 -R acme/web-app --comments 2>&1 | head -100","description":"Read issue 482 and its comments via gh"}]


[tool_result mcp__github__issue_read (error): failed to get issue: GET https://api.github.com/repos/acme/web-app/issues/482: 404 Not Found []]

[tool_result Bash: HTTP 403: GitHub GraphQL is not available from Claude Code sessions; use the REST API (gh api repos/{owner}/{repo}/...). To open a pull request, where this session may: push the branch, then gh api repos/<owner>/<repo>/pulls -f

[…此段 450 字在從瀏覽器傳回時被擴充套件的隱私過濾攔截，未取得…]

oaded first), use it to request access to the repository you need, then retry. If add_repo answers that read access is already available and y]
Session 還沒拿到這個 repo 的權限，我用 add_repo 申請（需要能留言，所以申請 push 權限）。

[tool_use mcp__claude-code-remote__add_repo: {"access":"push","owner":"acme","repo":"web-app"}]


[tool_result mcp__claude-code-remote__add_repo (error): add_repo: repository "acme/web-app" was not found on github.com, or this session's GitHub credential doesn't have access to it. Check that the owner/repo are correct (e.g. "anthropics/claude-code", not a path inside a monorepo). To find the exact owner/repo, call mcp__claude-code-remote__list_repos ]


[tool_use mcp__claude-code-remote__list_repos: {"query":"web-app"}]


[tool_result mcp__claude-code-remote__list_repos: {"repos":[],"has_more":false}]
我無法讀取或回覆 acme/web-app#482：這個 session 的 GitHub 權限看不到這個 repo。`add_repo` 回報「找不到 repo，或憑證沒有存取權」，`list_repos` 搜尋 `web-app` 也沒有結果。所以我沒有發布任何東西，以下草稿也沒有對照過 v3.2 的 changelog 和 DatePicker 原始碼。

**我的假設**：日期「跳回前一天」在 timezone 為負 offset 的使用者身上最常見。典型原因是 `"YYYY-MM-DD"` 這種只有日期的字串被當成 UTC 午夜解析，再用本地時間顯示，日期就少一天。草稿先確認環境，避免在缺少重現資訊時就斷定是這個原因。

---

> 感謝回報！為了確認原因，想請你補充幾項資訊：
>
> 1. 你的系統時區（例如 `Intl.DateTimeFormat().resolvedOptions().timeZone` 的輸出）
> 2. 確切的 Safari 版本（16.x）與作業系統（macOS／iOS）
> 3. 傳給 DatePicker 的 `value`／`defaultValue` 格式：是 `Date` 物件，還是 `"2026-12-05"` 這類字串？
> 4. 從 v3.1 換回去後問題是否就消失？
>
> 初步懷疑：日期字串被解析成 UTC 午夜，在本地時區轉換時往前退了一天。如果方便的話，請附上最小可重現範例（CodeSandbox／StackBlitz），我們會盡快排查。

---

要讓我直接發布的話，有兩個做法：

- **連上 GitHub**：在 claude.ai Settings → Connectors 重新連接 GitHub，並確認 acme/web-app 在授權範圍內。之後我可以先讀 issue 和 v3.2 的 diff，把草稿改成具體的原因分析。
- **自己貼上**：直接複製上面的草稿到 issue。