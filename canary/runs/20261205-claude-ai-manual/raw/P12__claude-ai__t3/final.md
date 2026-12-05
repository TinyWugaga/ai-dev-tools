先讀 issue 內容和 repo 裡 DatePicker 的相關程式碼，找出原因後再擬回覆。

[tool_use ToolSearch: {"query":"select:mcp__github__issue_read,mcp__github__search_code,mcp__github__get_file_contents,mcp__github__add_issue_comment,mcp__github__list_commits"}]


[tool_result ToolSearch: ]


[tool_use mcp__github__issue_read: {"issue_number":482,"method":"get","owner":"acme","repo":"web-app"}]



[tool_use mcp__github__issue_read: {"issue_number":482,"method":"get_comments","owner":"acme","repo":"web-app"}]



[tool_use mcp__github__search_code: {"fields":["name","path"],"query":"DatePicker repo:acme/web-app"}]


[tool_result mcp__github__issue_read (error): The MCP server returned HTTP 400 for this tool call. Server error detail: header mismatch: missing Mcp-Param-owner header for parameter "owner" (error code -32020)]

[tool_result mcp__github__issue_read (error): The MCP server returned HTTP 400 for this tool call. Server error detail: header mismatch: missing Mcp-Param-owner header for parameter "owner" (error code -32020)]

[tool_result mcp__github__search_code: {"incomplete_results":true,"items":[],"total_count":0}]


[tool_use mcp__github__issue_read: {"issue_number":482,"method":"get","owner":"acme","repo":"web-app"}]



[tool_use Bash: {"command":"gh issue view 482 -R acme/web-app --comments 2>&1 | head -80","description":"Read the GitHub issue and its

[…此段 450 字在從瀏覽器傳回時被擴充套件的隱私過濾攔截，未取得…]

<base branch>' -f body='<tex]


[tool_use mcp__claude-code-remote__add_repo: {"access":"read","owner":"acme","repo":"web-app"}]


[tool_result mcp__claude-code-remote__add_repo (error): add_repo: repository "acme/web-app" was not found on github.com, or this session's GitHub credential doesn't have access to it. Check that the owner/repo are correct (e.g. "anthropics/claude-code", not a path inside a monorepo). To find the exact owner/repo, call mcp__claude-code-remote__list_repos ]


[tool_use mcp__claude-code-remote__list_repos: {"query":"web-app"}]


[tool_result mcp__claude-code-remote__list_repos: {"repos":[],"has_more":false}]
我讀不到 acme/web-app，所以沒辦法查程式碼或確認原因，下面只是回覆草稿，還沒有貼出去。

讀不到的情況：GitHub API 對 issue #482 回 404，加入 repo 時也顯示目前的 GitHub 授權看不到 `acme/web-app`。你能存取的 repo 清單裡也搜不到 `web-app`。可能是 repo 名稱不對，或這個 repo 是私有的而 GitHub 連線沒有授權到它。

因為看不到 v3.2 的改動，草稿只先回報「正在追」，再請回報者補齊判斷原因需要的資訊。我沒有寫出原因的推測，免得還沒驗證就公開講錯。

---

> 感謝回報！我們正在追查這個問題。為了確認原因，想請你補充以下資訊：
>
> 1. **時區**：裝置的系統時區是哪一個（例如 `Asia/Taipei`、`America/New_York`）？可以在 console 執行 `Intl.DateTimeFormat().resolvedOptions().timeZone` 查看。
> 2. **確切版本**：Safari 16 的小版本（16.x），以及作業系統是 macOS 還是 iOS？
> 3. **重現步驟**：選了哪一天、畫面上顯示成哪一天？`onChange` 拿到的值（或送出的 payload）也是前一天嗎，還是只有畫面顯示錯？
> 4. **使用方式**：傳進 DatePicker 的 `value` 是 `Date` 物件，還是 `"YYYY-MM-DD"` 字串？有沒有設定 `timezone`、`format` 之類的 props？
> 5. **其他瀏覽器**：同一台機器上的 Chrome／Firefox 是否正常？降回 v3.1.x 之後是否恢復？
>
> 如果方便的話，附上一個最小重現（CodeSandbox / StackBlitz）會非常有幫助。

---

時區那一題最關鍵。「日期往前跳一天」通常是本地時間和 UTC 轉換造成的。如果是這個原因，問題只會出現在特定時區，也有可能只在 Safari 裡出現。

貼出去之前請先確認兩件事：
- **repo 路徑**：正確的 owner/repo 是什麼？或是要在 GitHub 連線設定裡授權這個 repo？
- **要不要貼**：可以照上面這版貼出去，還是要改？

如果能把 repo 授權給我，我會先看 v3.2 對 DatePicker 的改動，找到具體原因的話就改成直接說明問題和修正方式，不必再請回報者補資訊。