我先確認可用的文件類型，再建立設計文件。
[tool_use ToolSearch: {"query":"select:mcp__claude-artifacts__list_types,mcp__claude-artifacts__create_from_type,mcp__Claude_Docs__create"}]

[tool_result ToolSearch]

[tool_use mcp__claude-artifacts__list_types: {}]

[tool_result mcp__claude-artifacts__list_types]

[tool_use mcp__claude-artifacts__create_from_type: {"slug":"c8f0b311-af6a-4d22-a07b-61eb818fc35d","title":"DataTable Component 設計文件"}]

[tool_result mcp__claude-artifacts__create_from_type]

[tool_use mcp__Claude_Docs__guide: {"items":["topic.instructions","topic.editing"]}]

[tool_result mcp__Claude_Docs__guide]

[tool_use mcp__Claude_Docs__batch: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__batch]

[tool_use mcp__Claude_Docs__guide: {"items":["topic.index"]}]

[tool_result mcp__Claude_Docs__guide]

[tool_use mcp__Claude_Docs__guide: {"items":["topic.diagram"]}]

[tool_result mcp__Claude_Docs__guide]
大綱已建好，開始逐節填入，先寫摘要與假設。
[tool_use mcp__Claude_Docs__update: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__update]
接著寫 Props API。
[tool_use mcp__Claude_Docs__update: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__update]
Props API 完成，接著寫分頁。
[tool_use mcp__Claude_Docs__update: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__update]
接著寫排序。
[tool_use mcp__Claude_Docs__update: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__update]
接著寫欄位虛擬化。
[tool_use mcp__Claude_Docs__update: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__update]
接著寫鍵盤操作與 a11y。
[tool_use mcp__Claude_Docs__update: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__update]
接著寫遷移章節，順便把 a11y 章節提到的 `messages` 補進 Props 型別。
[tool_use mcp__Claude_Docs__update: 寫入 2 段文件內容]

[tool_result mcp__Claude_Docs__update]
Last prose section: tests and open questions.
[tool_use mcp__Claude_Docs__update: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__update]
最後補上架構總覽與資料管線圖。
[tool_use mcp__Claude_Docs__batch: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__batch]
Let me look at the rendered diagram to confirm the text isn't overflowing its boxes.
[tool_use ToolSearch: {"query":"select:mcp__Claude_Docs__read"}]

[tool_result ToolSearch]

[tool_use mcp__Claude_Docs__read: {"container":{"id":"5cc167b8-3103-4083-a7da-d2c60bac7591","kind":"project"},"engine":"widget","payload":{"kind":"screenshot"},"ref":{"id":"5ebfb339-4f]

[tool_result mcp__Claude_Docs__read]
《DataTable Component 設計文件》寫好了，你可以直接改，或在想調整的地方留言，我再修。

我沒看到現有 `Table` 的程式碼，所以遷移章節裡的 props 對照表是照常見的 `columns` + `data` 寫法推的。拿到實際的型別之後，這張表要再對一次。

有一個設計決定我想先提出來：文件目前用一個 `mode: 'server'` 同時切換排序和分頁。如果現有頁面有「分頁在前端做、排序交給 API」這種混合用法，就應該拆成 `manualSorting` 和 `manualPagination` 兩個 prop，我比較傾向拆開。這一點已經列在文件最後的待決問題裡。

[文件內容摘要（擷取工具只保留結構）：共 306 行、11324 字；標題：
# DataTable Component 設計文件
## 摘要與前提
## Props API
## 分頁
## 排序
## 欄位虛擬化
## 鍵盤操作與 a11y
## 從現有 Table 遷移
## 測試策略與未決問題
## 架構總覽
]