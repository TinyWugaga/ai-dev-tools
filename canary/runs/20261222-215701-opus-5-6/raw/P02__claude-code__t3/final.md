選 **Zustand，前提是 server state 交給 TanStack Query、表單交給 React Hook Form**。這兩塊拆出去後，80 頁後台真正的 global state 通常只剩登入者與權限、目前租戶、UI 偏好、跨頁 wizard 草稿，用不到更重的方案。

| | 適合的情況 | 在這個專案的代價 |
|---|---|---|
| **Zustand** | global state 少、彼此獨立 | 幾乎不限制寫法，store 邊界與 selector 要靠團隊規範 |
| **Redux Toolkit** | client state 複雜、多人協作需要強制一致、要追查 action 歷程 | 剩餘 state 很少時，slice 與 dispatch 的樣板不划算 |
| **Jotai** | 大量細粒度、互相衍生的 state，例如試算表、畫布編輯器 | atom 容易散落各處，80 頁規模下難追依賴關係 |

以下任一成立，我會改選 Redux Toolkit：

- 想用 RTK Query 管 server state，單一套件全包，此時就不需要 TanStack Query。
- 團隊已熟 Redux，或既有程式碼已在用。
- 有複雜的跨模組 client 流程，例如多步驟審批編輯器需要 undo 或操作回放。

選 Zustand 的話，一開始就要定下三條規範：

- **API 資料不進 store**：把 response 複製進 Zustand 會產生兩份資料來源，mutation 後容易出現列表已更新、詳情仍是舊值。
- **篩選、分頁、排序放 URL**：重新整理與分享連結才能還原畫面。
- **依領域拆 store，只匯出 selector hook**：例如匯出 `useCurrentTenant()`，不讓元件直接訂閱整個 store。

另外，B2B 後台若能切換租戶，切換時要同時重置 Zustand store 並清掉 query cache，query key 也要帶 tenant ID，否則可能顯示前一個租戶的資料。