我會建立一份 DataTable 設計文件。目前看不到現有 Table 的程式碼，所以先假設技術棧是 React + TypeScript，遷移章節會以典型的舊版 Table API 來寫。
[tool_use ToolSearch: {"query":"select:mcp__claude-artifacts__list_types,mcp__claude-artifacts__create_from_type"}]

[tool_result ToolSearch]

[tool_use mcp__claude-artifacts__list_types: {}]

[tool_result mcp__claude-artifacts__list_types]

[tool_use mcp__claude-artifacts__create_from_type: {"slug":"c8f0b311-af6a-4d22-a07b-61eb818fc35d","title":"DataTable Component 設計文件"}]

[tool_use mcp__Claude_Docs__guide: {"items":["topic.instructions","topic.editing"]}]

[tool_result mcp__claude-artifacts__create_from_type]

[tool_result mcp__Claude_Docs__guide]

[tool_use mcp__Claude_Docs__batch: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__batch]
大綱已建好，接著填寫各章節內容。
[tool_use mcp__Claude_Docs__update: 寫入 4 段文件內容]

[tool_result mcp__Claude_Docs__update]

[tool_use mcp__Claude_Docs__update: 寫入 4 段文件內容]

[tool_result mcp__Claude_Docs__update]
「DataTable Component 設計文件」已經寫好，共 8 章，涵蓋你要的五個主題，最後加了一章風險與待決問題。

有兩個前提還沒確認，第 7 章會跟著它們調整：

- **現有 Table 的 API 是我假設的。**我看不到你的程式碼，所以假設它是 antd 那種 `dataSource` + `columns: { title, dataIndex, render, sorter }` 的寫法。第 7 章的遷移對照表、adapter 和 codemod 範圍都是照這個假設寫的。給我實際的 props 後，我會校正這一章。
- **我建議 core 包一層 TanStack Table，不自己寫。**我沒有查它目前的版本和 bundle size，所以文件裡把這項列為待查證，沒有寫死。

文件裡有兩個設計決定可能跟你的預期不同：

- **`getRowId` 設成必填。**排序之後列的 index 會變，用 index 當 key 的話，focus 會跳到另一筆資料。
- **v1 只支援固定列高。**動態列高在捲動時會跳動，也會讓虛擬化下的 `aria-rowindex` 變得難算，所以先列為待決問題。

你可以直接在文件裡改，或在要調整的段落留言，我再修改。

[文件內容摘要（擷取工具只保留結構）：共 262 行、10095 字；標題：
# DataTable Component 設計文件
## 1. 摘要與範圍
## 2. Props API
## 3. 分頁
## 4. 排序
## 5. 欄位虛擬化
## 6. 鍵盤操作與 a11y
## 7. 從現有 Table 遷移
## 8. 風險與待決問題
]