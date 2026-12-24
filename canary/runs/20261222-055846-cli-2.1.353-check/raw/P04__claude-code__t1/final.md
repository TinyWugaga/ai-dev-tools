我把設計文件寫好了，放在 `docs/datatable-design.md`。工作目錄原本是空的，所以舊版 Table 怎麼遷移是照假設寫的：我假設它是 React + TypeScript、antd 風格的 `columns` + `dataSource`。第 7.1 節的 props 對照表要拿實際的舊程式碼重新校正。

文件裡幾個你可能想挑戰的決策：

- **架構**：狀態邏輯全部放在 `useDataTable` 這個 hook，`<DataTable>` 只負責 render。我沒有直接包 TanStack Table，因為它的型別會跑進我們的公開 API。之後要做分組或篩選時，可以在 hook 內部換成 TanStack，公開 API 不用改。
- **API 上的硬性要求**：`getRowId`、`columns[].width`、`caption` 都設成必填，用型別擋住三種問題：排序後焦點對到錯的列、欄位虛擬化算不出位置、表格缺無障礙名稱。client 或 server 模式用 `dataMode` 明確指定，不從 `rowCount` 推斷。這樣忘了傳 `rowCount` 時不會默默退回在 client 端分頁。
- **欄位虛擬化**：只支援固定寬度，欄位超過 30 欄才自動開啟，釘選欄不參與虛擬化。焦點位置存在 state 裡，所以焦點所在的儲存格被移出 DOM 也不會遺失。列虛擬化 v1 不做，只在 hook 預留擴充點。
- **鍵盤與 a11y**：只有表格可互動時才加 `role="grid"` 並啟用方向鍵導覽，純展示的表格維持原生 table。`aria-rowindex` 和 `aria-colindex` 填全域位置，螢幕閱讀器在虛擬化或分頁時也能報對位置。按 F2 進入儲存格內的元素操作，Esc 退回。
- **遷移**：分四個階段：先用 `LegacyTable` adapter 讓所有舊頁面零修改換到新內核，再用 codemod 批次轉換，接著用 ESLint 禁止新增舊 Table 的 import，最後移除舊元件。要特別注意頁碼從 1-based 改成 0-based，這是最容易出錯的地方。

還沒驗證的部分：三張 Mermaid 圖沒有實際 render 過，文件寫完後也沒有另外做一次完整重讀檢查。

待決事項列在第 9 節：舊 Table 的實際 API 和使用量、列虛擬化要不要排進 v1、server 模式要不要提供 URL 同步的 helper。

下一步建議先盤點舊 Table 的使用處，例如統計各 props 出現幾次。盤點結果能同時校正第 7.1 節的對照表，也能決定 `filters` 和 `expandable` 要不要排進 v1。