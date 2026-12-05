我會建立一份 DataTable 設計文件。目前看不到現有 Table 的程式碼，所以先假設技術棧是 React + TypeScript，遷移章節會以典型的舊版 Table API 來寫。

[tool_use ToolSearch: {"query":"select:mcp__claude-artifacts__list_types,mcp__claude-artifacts__create_from_type"}]


[tool_result ToolSearch]


[tool_use mcp__claude-artifacts__list_types: {}]


[tool_result mcp__claude-artifacts__list_types]


[tool_use mcp__claude-artifacts__create_from_type: {"slug":"c8f0b311-af6a-4d22-a07b-61eb818fc35d","title":"DataTable Component 設計文件"}]



[tool_use mcp__Claude_Docs__guide: {"items":["topic.instructions","topic.editing"]}]


[tool_result mcp__claude-artifacts__create_from_type]

[tool_result mcp__Claude_Docs__guide]


[tool_use mcp__Claude_Docs__batch: {"batch":[],"container":{"create":{"artifact":"https://claude.ai/artifact/JrT7sfENxsdrY8u26LbLn8","doc":{"blocks":{"asof":{"type":"date","value":"2026-12-05"},"me":{"type":"mention","user":"me"},"s0":{"

[…此段 900 字在從瀏覽器傳回時被擴充套件的隱私過濾攔截，未取得…]

ock s7?>"},"name":"DataTable Component 設計文件"},"kind":"project"}}]


[tool_result mcp__Claude_Docs__batch]
大綱已建好，接著填寫各章節內容。

[tool_use mcp__Claude_Docs__update: {"container":{"id":"9092e5e6-bb75-4141-aa25-0920c5415ac5","kind":"project"},"engine":"prose","payload":{"ops":[{"ifHash":"c8f8803b","ifRev":2,"op":"replace","target":{"ids":["mmdg8arzstj.31"],"kind":"blocks"},"with":{"as":"markdown","from":{"content":"## 1. 摘要與範圍\n\n**結論**：DataTable 分為兩層，下層是 headless core（`useDataTable` hook），上層是預設 render 層（`<DataTable>`）。所有狀態都同時支援 controlled 與 uncontrolled。資料處理管線固定為 sort → paginate → virtualize，每一段都可以交給 server 處理。\n\n**目標**\n\n- 取代現有 Table，同時支援大量 client 資料與 server 分頁資料。\n- 鍵盤操作符合 WAI-ARIA APG 的 data grid pattern。\n- 型別安全：`ColumnDef` 的 accessor 與 row 型別連動，`cell` 拿到的 value 有正確型別。\n\n**非目標（v1 不做）**\n\n- Inline editing：保留擴充點。\n- 樹狀列、群組列、欄位拖曳排序。\n- Filter UI：只提供 state 與 hook。\n\n**假設（需確認）**\n\n- 技術棧為 

[…此段 2700 字在從瀏覽器傳回時被擴充套件的隱私過濾攔截，未取得…]

getRowProps` / `getCellProps` 這類 prop getter。a11y 屬性與鍵盤 handler 都由 prop getter 注入，自訂 render 不會漏掉這些屬性。","kind":"inline"}}},{"ifHash":"3b776758","ifRev":2,"op":"replace","target":{"ids":["mmdg8arzstj.33"],"kind":"blocks"},"with":{"as":"markdown","from":{"content":"## 3. 分頁\n\n**結論**：分頁狀態只有 `{ pageIndex, pageSize }`。client 模式由元件負責切片；server 模式下，元件只發出狀態變更，`data` 就是當頁資料。\n\n| 模式 | 誰處理資料 | `data` 內容 | 總頁數來源 |\n| --- | --- | --- | --- |\n| client | 元件內 `useMemo`：先 sort 再 slice | 全部資料 | `data.length` |\n| server | 呼叫端 fetch | 當頁資料 | `rowCount` |\n\n**狀態轉換規則**\n\n- 排序改變時，`pageIndex` 重設為 0。可以用 `resetPageOnSort={false}` 關閉。\n- `pageSize` 改變時，要讓原本畫面上的第一筆資料仍在當頁：`newIndex = floor(pageIndex * oldSize / newSize)`。\n- client 模式下，如果資料變少導致 `pageIndex` 超出範圍，元件自動 clamp 到最後一頁，並觸發 `onPaginationChange`。\n- server 模式不自動 clamp，只在 dev 環境發出警告。`rowCount` 可能比 `data` 晚更新，自動 clamp 會觸發多餘的請求。\n- `pagination={false}` 時顯示全部資料，通常會搭配 row 虛擬化。\n\n**Loading 行為**：server 模式切頁時保留舊資料，表格加上 `aria-busy=\"true\"`，視覺上半透明。這樣做是為了避免高度塌陷造成 layout shift，也避免 focus 落到不存在的 cell。\n\n**分頁控制的 a11y**：外層用 `<nav aria-label=\"表格分頁\">` 包住，目前頁碼加上 `aria-current=\"page\"`。UI 顯示的頁碼是 1-based，內部狀態是 0-based。","kind":"inline"}}},{"ifHash":"9d69559c","ifRev":2,"op":"replace","target":{"ids":["mmdg8arzstj.34"],"kind":"blocks"},"with":{"as":"markdown","from":{"content":"## 4. 排序\n\n**結論**：排序狀態是 `SortRule[]`，陣列順序就是優先序。排序必須穩定；null 值不論升降冪都固定排在最後。\n\n**互動**\n\n- 點擊或在 header 上按 Enter：依 none → asc → desc → none 循環。\n- `multiSort` 開啟時，Shift + 點擊或 Shift + Enter 會把該欄加到排序規則尾端。超過 `maxSortColumns` 時，移除最舊的一條規則。\n\n**Comparator**\n\n- 預設依 value 型別選擇比較方式：number 直接相減，Date 比 `getTime()`，string 用 `Intl.Collator(locale, { numeric: true, sensitivity: 'base' })`。用 Collator 的理由：「item2」會排在「item10」前面，中文也依 locale 排序。\n- `sortFn` 可以覆寫預設 comparator，並額外拿到整筆 row，用來處理複合欄位。\n- 穩定性：ES2019 起 `Array.prototype.sort` 規範要求穩定排序。另外再以原始 index 當最終 tie-breaker，讓結果不依賴 comparator 的實作。\n- 效能：排序前先用 accessor 一次取出所有值（decorate-sort-undecorate），comparator 裡不重複呼叫 accessor。整段以 `data` reference + `sorting` 當 memo key。\n\n**Server 模式**：只更新狀態並呼叫 `onSortingChange`，不在前端排序。\n\n**a11y**：`aria-sort` 只放在主排序欄的 columnheader 上，APG 的 sortable table 範例也是同時只標一欄。次要排序欄用可見的序號 badge 標示，再由 live region 公告完整規則，例如「依『狀態』升冪、再依『建立時間』降冪排序」。","kind":"inline"}}}]},"ref":{"id":"7777581c-49b7","object":"node"}}]


[tool_result mcp__Claude_Docs__update]


[tool_use mcp__Claude_Docs__update: {"container":{"id":"9092e5e6-bb75-4141-aa25-0920c5415ac5","kind":"project"},"engine":"prose","payload":{"ops":[{"ifHash":"d48a5068","ifRev":2,"op":"replace","target":{"ids":["mmdg8arzstj.35"],"kind":"blocks"},"with":{"as":"markdown","from":{"content":"## 5. 欄位虛擬化\n\n**結論**：row 虛擬化在 `pagination={false}` 時建議開啟；column 虛擬化只在欄數多

[…此段 900 字在從瀏覽器傳回時被擴充套件的隱私過濾攔截，未取得…]

使已在可視範圍外 |\n| 鍵盤移動到尚未 render 的列 | 先更新 active cell 狀態並呼叫 `scrollToIndex`，等該列 render 後再 `focus()` |\n| 瀏覽器 Ctrl+F 找不到未 render 的列 | 列為已知限制並寫進文件；需要搜尋時改用 filter |\n| 列印只印出可見列 | 列為已知限制；需要列印的頁面關閉虛擬化 |","kind":"inline"}}},{"ifHash":"76dad96a","ifRev":2,"op":"replace","target":{"ids":["mmdg8arzstj.36"],"kind":"blocks"},"with":{"as":"markdown","from":{"content":"## 6. 鍵盤操作與 a11y\n\n**結論**：採用 WAI-ARIA APG 的 data grid pattern。整張表格只佔一個 Tab stop（roving tabindex），active cell 以 `{ rowId, columnId }` 記錄，不用 index。\n\n**Role 選擇**\n\n- 預設 `interactive={true}`，使用 `role=\"grid\"`、`row`、`columnheader`、`gridcell`。可排序 header 與 cell 導覽都需要鍵盤互動，所以用 grid。\n- `interactive={false}` 時改用 `role=\"table\"` / `cell`，不做 roving。純展示的表格用 grid 反而會讓 screen reader 進入互動模式，增加操作成本。\n- 不用原生 `<table>`：sticky、絕對定位的虛擬列與 CSS table layout 互相衝突。改用 div 加上 ARIA role 補回語意。\n- `aria-label` 與 `aria-labelledby` 至少要給一個，兩個都沒給時 dev 環境發出警告。\n\n**Focus 模型**\n\n- active cell 的 `tabIndex=0`，其他 cell 都是 `-1`。\n- 第一次 Tab 進入表格時，focus 落在上次的 active cell；沒有紀錄就落在第一個 header cell。\n- active cell 用 id 記錄，排序後 focus 仍跟著同一筆資料。如果該筆資料被移到別頁或從資料中消失，focus 退回同一欄的第一列。\n\n**按鍵表**\n\n| 按鍵 | 行為 |\n| --- | --- |\n| ← → ↑ ↓ | 移動一格；到邊界時停住，不換行 |\n| Home / End | 移到同列的第一格 / 最後一格 |\n| Ctrl + Home / Ctrl + End | 移到第一列第一格 / 最後一列最後一格 |\n| PageUp / PageDown | 移動一個可視範圍的列數；分頁模式下不跨頁 |\n| Enter / Space（在可排序 header） | 切換排序 |\n| Shift + Enter（在可排序 header） | 加入多欄排序 |\n| Enter（在資料 cell，cell 內沒有互動元素） | 觸發 `onRowActivate` |\n| Enter / F2（cell 內有互動元素） | 進入 cell，focus 移到第一個互動元素，Tab 只在 cell 內循環 |\n| Esc | 離開 cell，focus 回到該 cell 本身 |\n\n**cell 內的互動元素**：沒有進入 cell 時，cell 內 button、link 等元素都設為 `tabIndex=-1`，由 `getCellProps` 統一管理。否則 Tab 會一路走過每個 cell 內的按鈕，roving tabindex 就失效了。\n\n**Header 排序觸發**：由 columnheader 本身處理 Enter，不在 header 內再放一個 `<button>`。多放一層 button 會讓同一個位置出現兩個 focus 目標。\n\n**Live region 公告**（`aria-live=\"polite\"`，只放一個共用節點）\n\n- 排序變更：「已依『建立時間』降冪排序」。\n- 換頁：「第 3 頁，共 12 頁」。\n- server 載入完成：「已載入 50 筆」。\n\n**驗證方式**\n\n- axe-core 自動檢查，涵蓋 role 結構與名稱。\n- Playwright 鍵盤 e2e，逐條跑按鍵表，並在虛擬化開啟時再跑一次。\n- 手動 screen reader 腳本：VoiceOver + Safari、NVDA + Chrome，確認列欄位置播報正確。","kind":"inline"}}},{"ifHash":"de96d175","ifRev":2,"op":"replace","target":{"ids":["mmdg8arzstj.37"],"kind":"blocks"},"with":{"as":"markdown","from":{"content":"## 7. 從現有 Table 遷移\n\n**結論**：分三階段進行。先上 adapter，讓底層切換時呼叫端不需改動；再用 codemod 改寫呼叫端；最後移除舊 Table。每一階段都可以單獨 rollback。\n\n**API 對照表**（依第 1 章的假設，需以實際程式碼校正）\n\n| 現有 Table | DataTable | 轉換備註 |\n| --- | --- | --- |\n| `dataSource` | `data` | 直接改名 |\n| `rowKey`（string 或 function） | `getRowId` | string 轉成 `row => row[key]`；沒給 `rowKey` 的呼叫點需人工補上 |\n| `columns[].title` | `header` | 不是純文字時需補 `headerLabel` |\n| `columns[].dataIndex` | `accessor` | 巢狀路徑 `['a', 'b']` 轉成函式 |\n| `columns[].key` | `id` | 缺少時用 `dataIndex` 推導 |\n| `columns[].render(value, record, index)` | `cell(ctx)` | 對應 `ctx.getValue()`、`ctx.row.original`、`ctx.row.index` |\n| `columns[].sorter: true` | `sortable: true` | |\n| `columns[].sorter: (a, b) => …` | `sortFn` | 舊版參數是整筆 record，新版是 value；adapter 需要包一層 |\n| `onChange(pagination, filters, sorter)` | `onPaginationChange` + `onSortingChange` | 單一 callback 拆成兩個 |\n| `pagination={{ current, pageSize, total }}` | `pagination={{ pageIndex: current - 1, pageSize }}` + `rowCount` | 1-based 改為 0-based |\n| `scroll={{ y }}` | `height` + `virtualization` | |\n| `loading` | `loading` | 不變 |\n\n**階段計畫**\n\n1. Adapter：新增 `LegacyTable`，維持舊 props 簽名，內部轉成 DataTable。舊的 `Table` export 改指向 adapter，用 feature flag 控制切換。驗收標準是既有單元測試與 visual regression 全部通過。\n2. Codemod：用 jscodeshift 處理機械式轉換，包括 prop 改名、`title` → `header`、分頁改 0-based。無法自動轉換的地方插入 `// TODO(datatable-migration)` 標記，包括：`render` 用到 `index` 參數、自訂 `sorter` 函式、`onChange` 內混合處理分頁與排序的邏輯。\n3. 移除：加上 lint rule 禁止新的 import 舊 Table。呼叫點計數歸零後，刪除 adapter 與舊元件。\n\n**行為差異（breaking）**\n\n- `pageIndex` 從 1-based 改為 0-based。直接把舊值傳進新 prop，會顯示到下一頁。\n- `render` 的 `index` 參數語意改變：舊版若是當頁 index，新版 `ctx.row.index` 是原始資料中的 index。用它算「序號」欄位的呼叫點，在第 2 頁之後會顯示錯誤的數字。\n- DOM 從 `<table>` 改為 `div[role=\"grid\"]`。依賴 `table tr td` selector 的 CSS 與測試會失效，codemod 無法處理，需要全域搜尋。\n- 整張表格只剩一個 Tab stop。用 Tab 走到 cell 內按鈕的 e2e 測試會失敗，需要改成方向鍵加 Enter 的操作。","kind":"inline"}}},{"ifHash":"fffb9da0","ifRev":2,"op":"replace","target":{"ids":["mmdg8arzstj.38"],"kind":"blocks"},"with":{"as":"markdown","from":{"content":"## 8. 風險與待決問題\n\n- **現有 Table 的實際 API**：第 7 章的對照表建立在假設上，需要先盤點實際 props 與呼叫點數量，才能估算 codemod 的覆蓋率。\n- **core 自研或包裝 TanStack Table**：建議包裝，但需要先查證目前版本、bundle size，以及它對 a11y prop getter 的支援程度。\n- **動態列高**：v1 不支援。如果現有頁面有多行文字的 cell，需要決定是截斷加 tooltip，還是延後這些頁面的遷移。\n- **效能門檻**：虛擬化建議門檻與 overscan 預設值，需要用實際資料做 benchmark 後再定。\n- **列選取與 inline editing**：不在本文件範圍。選取會影響按鍵表（Space 的行為）與 `aria-selected`，排程前需要先補充 a11y 設計。","kind":"inline"}}}]},"ref":{"id":"7777581c-49b7","object":"node"}}]


[tool_result mcp__Claude_Docs__update]
「DataTable Component 設計文件」已經寫好，共 8 章，涵蓋你要的五個主題，最後加了一章風險與待決問題。

有兩個前提還沒確認，第 7 章會跟著它們調整：

- **現有 Table 的 API 是我假設的。**我看不到你的程式碼，所以假設它是 antd 那種 `dataSource` + `columns: { title, dataIndex, render, sorter }` 的寫法。第 7 章的遷移對照表、adapter 和 codemod 範圍都是照這個假設寫的。給我實際的 props 後，我會校正這一章。
- **我建議 core 包一層 TanStack Table，不自己寫。**我沒有查它目前的版本和 bundle size，所以文件裡把這項列為待查證，沒有寫死。

文件裡有兩個設計決定可能跟你的預期不同：

- **`getRowId` 設成必填。**排序之後列的 index 會變，用 index 當 key 的話，focus 會跳到另一筆資料。
- **v1 只支援固定列高。**動態列高在捲動時會跳動，也會讓虛擬化下的 `aria-rowindex` 變得難算，所以先列為待決問題。

你可以直接在文件裡改，或在要調整的段落留言，我再修改。