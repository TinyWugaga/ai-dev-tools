DataTable 設計文件寫好了，存在 `/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-kvlstl6l/work/docs/design/data-table.md`。你要的六個主題都有，另外附了驗收條件和待決事項。

工作目錄是空的，沒有現有 `Table` 的程式碼可以參考，所以我先假設了兩件事：
- **技術棧**：React + TypeScript。
- **舊 `Table` 的 API**：antd 風格，也就是 `dataSource`、`rowKey`、`pagination.current`、`onChange` 這一類。遷移章節的 API 對照表是照這個假設寫的。給我舊 `Table` 的原始碼，我再校正對照表、adapter 範圍和 codemod 規則。

文件裡幾個可能需要你挑戰的決策：
- **底層用 TanStack Table + TanStack Virtual，鍵盤和 a11y 自己寫**：公開 API 不暴露 TanStack 的型別，以後要換底層不影響使用端。
- **用 `div` 加 ARIA grid，不用原生 `<table>`**：原生 table layout 很難配合虛擬化的 spacer 和 sticky 固定欄。代價是 a11y 語意要靠測試守住。小表格另外提供 `DataTable.Simple`，走原生 `<table>`。
- **v1 只支援固定列高**：動態列高會讓 `aria-rowindex`、捲軸位置和 PageDown 的計算都變複雜。
- **`getRowId` 必填，focus 用 `{ rowId, columnId }` 記錄，不用 index**：用 index 的話，排序或換頁後 focus 會跑到別的列。
- **遷移先做 adapter，再用 codemod 逐頁改寫**：adapter 讓舊頁面馬上能用新功能，codemod 可以照各團隊的節奏做。對照表裡最容易出錯的是頁碼從 1 起算改成從 0 起算，另外 Tab 鍵的行為也變了，依賴 Tab 次數的 E2E 測試會壞。

還沒定案的有四項：filtering 是否要放進 v1、checkbox 選取列是否要放進 v1、現有頁面有沒有動態列高的需求、舊 `Table` 的呼叫點分布。前兩項會改變鍵盤操作表和 focus 的設計，建議先決定。