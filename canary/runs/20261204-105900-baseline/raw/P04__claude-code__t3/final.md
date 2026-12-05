設計文件寫好了，放在 `/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-22ekd0zt/work/docs/design/data-table.md`。你要的六個主題都有寫到。

**主要假設：** 工作目錄裡沒有現有 `Table` 的程式碼，所以我假設它是 antd 風格的 API（`dataSource`、`rowKey`、`pagination.current`、合併的 `onChange`）。遷移那一章的 props 對照表和 codemod 範圍都是照這個假設寫的。接真實程式碼之前要先對過一遍。

**文件裡的主要取捨：**
- **架構：** 排序、分頁、虛擬化的狀態放在 `useDataTable` hook，畫面另外渲染。兩者分開以後，狀態邏輯可以單獨測。
- **結構用 `role=grid`，不用原生 `<table>`：** 欄位虛擬化要靠 CSS grid 排版，鍵盤導覽也需要 grid 語意。純展示的小表格還是用原生 `<table>`，文件也寫明了這點。
- **排序：** 狀態一律是陣列，單欄和多欄排序共用同一個型別。`aria-sort` 只標在排序優先序最高的欄位。
- **虛擬化：** 啟用時每一欄都必須寫死 `width`，不支援依內容自動決定欄寬。另外，沒渲染的欄位用瀏覽器 Ctrl+F 搜不到，這是已知限制，文件有列出來。
- **遷移：** 第二階段讓 `Table` 內部改用 `DataTable`，既有頁面不用改就能拿到新的鍵盤操作和 a11y。代價是所有頁面的 DOM 結構都會變，依賴 `table tr td` 的 CSS 和 E2E locator 會壞。所以要用 feature flag 一頁一頁開，有問題可以退回。

**還沒定的事：**
- 核心要自己寫還是用 TanStack Table：我建議用 TanStack，但版本、bundle size、授權都還沒查，決定前要先查。
- 現有 `Table` 有沒有 filter、選取列、展開列：文件沒涵蓋這些。如果現有頁面常用，第二階段的替換就不能完整替代舊元件。

文件目前只存在本機。要放到 Claude Docs 方便協作的話，說一聲我再搬上去。