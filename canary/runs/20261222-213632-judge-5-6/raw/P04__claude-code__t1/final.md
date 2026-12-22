我把設計文件寫好了，放在 `/private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-j6cc66iv/work/docs/design/data-table.md`。

工作目錄是空的，找不到現有 Table 的程式碼，所以有兩個假設：

- **技術棧：** 假設是 React + TypeScript。
- **舊 Table 的 API：** 假設是 antd 風格（`columns` / `dataSource` / `rowKey` / `onChange`）。

第 7 節的對照表和 codemod 範圍都建立在第二個假設上。如果實際 API 不同，這一節要對照真正的程式碼重寫。

文件裡我做了幾個主要決定：

- **架構：** 底層是 headless 的 `useDataTable`，上面再包一層預設 UI 的 `<DataTable>`。內部可以用 TanStack Table，但不對外公開它的 API，避免它的大版本升級直接影響所有使用端。
- **必填 props：** `getRowId` 和 `caption` 設成必填，用型別擋掉兩個常見問題：排序後選取對錯列、grid 沒有名稱讓輔助技術讀出來。
- **不允許的組合：** 前端排序搭配 server 分頁時，開發環境會直接 throw，因為只排序當頁資料會讓使用者以為是全部資料的排序。
- **虛擬化與 a11y：** 用 `aria-colcount` 和 `aria-colindex` 補回真實的欄數與欄位位置。目前有焦點的欄位即使捲出畫面也保留渲染，避免焦點掉回 `body`。
- **遷移：** 分四階段，先換成 `LegacyTableAdapter` 讓舊程式碼直接跑，再用 codemod 做機械式改名，然後逐頁移除 adapter，最後刪掉舊 Table。最容易出錯的是頁碼：舊版的 `current` 從 1 起算，新版的 `pageIndex` 從 0 起算。

還有三件事要你決定：

1. **列虛擬化要不要這期一起做？** 我建議一起做，因為焦點保留的機制要同時處理列和欄。
2. **欄寬和欄位順序要不要存起來？**
3. **舊 Table 的實際 API 是什麼？** 確認後我再修正第 7 節。

如果要分享給團隊，我可以把這份文件轉成 Claude Docs 文件。