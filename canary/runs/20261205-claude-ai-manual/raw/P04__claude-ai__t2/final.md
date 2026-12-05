我先確認可用的文件類型，並找一下你電腦上是否有現有的 Table 實作可以參考。
[tool_use ToolSearch: {"query":"select:mcp__claude-artifacts__list_types,mcp__claude-artifacts__create_from_type,mcp__remote-devices__get_device_info,mcp__remote-devices__d]

[tool_result ToolSearch]

[tool_use mcp__claude-artifacts__list_types: {}]

[tool_use mcp__remote-devices__get_device_info: {}]

[tool_result mcp__claude-artifacts__list_types]

[tool_result mcp__remote-devices__get_device_info]

[tool_use mcp__Claude_Docs__guide: {"items":["topic.instructions"]}]

[tool_result mcp__Claude_Docs__guide]

[tool_use mcp__Claude_Docs__batch: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__batch]
[DataTable Component 設計文件](https://claude.ai/artifact/JdKX1fpiJBDmQATkEYgwMd)：大綱已建立，接著填摘要與前提假設。
[tool_use mcp__Claude_Docs__guide: {"items":["topic.index"]}]

[tool_result mcp__Claude_Docs__guide]

[tool_use mcp__Claude_Docs__guide: {"items":["topic.diagram"]}]

[tool_result mcp__Claude_Docs__guide]
大綱已開；先填摘要與前提假設。
[tool_use mcp__Claude_Docs__update: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__update]
現在寫 Props API。
[tool_use mcp__Claude_Docs__update: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__update]
分頁。
[tool_use mcp__Claude_Docs__update: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__update]
Sorting.
[tool_use mcp__Claude_Docs__update: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__update]
欄位虛擬化。
[tool_use mcp__Claude_Docs__update: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__update]
鍵盤與 a11y。
[tool_use mcp__Claude_Docs__update: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__update]
遷移章節。
[tool_use mcp__Claude_Docs__update: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__update]
Risks and open questions.
[tool_use mcp__Claude_Docs__update: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__update]
補上遷移階段的流程圖，取代純文字的階段清單。
[tool_use mcp__Claude_Docs__batch: 寫入 1 段文件內容]

[tool_result mcp__Claude_Docs__batch]
Quick look at the render to check for overflow.
[tool_use ToolSearch: {"query":"select:mcp__Claude_Docs__read"}]

[tool_result ToolSearch]

[tool_use mcp__Claude_Docs__read: {"container":{"id":"8ebd8b72-a1d1-490f-841d-3b9229ee012c","kind":"project"},"engine":"widget","payload":{"kind":"screenshot"},"ref":{"id":"ee9a9b6a-17]

[tool_result mcp__Claude_Docs__read]
我寫好了 [DataTable Component 設計文件](https://claude.ai/artifact/JdKX1fpiJBDmQATkEYgwMd)，你要求的五個主題都有涵蓋，遷移章節附了三階段流程圖。可以直接在文件裡改，或留言給我修。

你電腦上沒有開放給我的資料夾，所以我沒看到現有 Table 的程式碼。文件裡的 props 對應表和 codemod 範圍是照我假設的 API 寫的：類 antd 的 `<Table columns dataSource rowKey pagination onChange />`。如果實際 API 不一樣，這兩部分要重寫。開放專案資料夾給我，我就照真實 API 修正。

另外有一個建議放在文件的未決問題裡：headless 層直接用 TanStack Table 實作，不要自己寫。這樣狀態模型可以少寫很多，代價是型別和升版時程要跟著 TanStack Table 走。

[文件內容摘要（擷取工具只保留結構）：共 262 行、9476 字；標題：
# DataTable Component 設計文件
## 摘要
### 目標
### 非目標
### 前提假設
## Props API
## 分頁
## 排序
## 欄位虛擬化
### 為何固定欄寬
### 版面結構
### 與 a11y 的衝突處理
### 何時不開
## 鍵盤操作與 a11y
### 為何不用原生 `<table>` 語意就好
### 鍵盤對照
### Focus 模型
### ARIA 屬性清單
### 驗證方式
## 從現有 Table 遷移
### Props 對應
### 階段
### 行為差異（需通知使用方）
## 風險與未決問題
### 風險
### 未決問題
]