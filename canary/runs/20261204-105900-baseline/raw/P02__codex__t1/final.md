**推薦 Zustand 作為全域 client state；server state 用 TanStack Query，表單狀態留在表單層。**

80 個頁面本身不足以構成選 Redux Toolkit 的理由。若 server state 和大量表單才是主要複雜度，把它們塞進全域 store 會讓快取、失效、欄位驗證和暫存編輯狀態混在一起。Zustand 適合承載少量跨頁共享狀態，例如登入者、租戶、導覽狀態和全域 UI 偏好；它提供 selector 訂閱，API 也較輕量。[Zustand 官方文件](https://zustand.docs.pmnd.rs/learn/getting-started/introduction.html)

| 選項 | 適合情境 | 對這個 SPA 的判斷 |
|---|---|---|
| **Zustand** | 少量跨頁共享的 client state，想保持簡單、低樣板 | **首選**；用 feature slices 和明確的 state 邊界，避免它變成第二份 server cache |
| Redux Toolkit | 需要嚴格的 action/reducer 流程、集中除錯，或跨功能的複雜工作流程 | 若團隊需要統一治理，選 RTK；需要 Redux 時，官方建議用 RTK，server fetching 可搭 RTK Query。[Redux Style Guide](https://redux.js.org/style-guide/)、[RTK Query](https://redux.js.org/toolkit/rtk-query) |
| Jotai | 狀態天然由許多細粒度、互相依賴的 atoms 組成 | 若主要是複雜衍生 UI state 才選；一般後台領域資料與跨頁流程，我不會把它當預設。[Jotai 官方文件](https://jotai.org/) |

我會把資料分成三層：**TanStack Query 管 API 資料與快取；表單庫管欄位值、驗證與 dirty state；Zustand 只放真正跨頁共享的 client state。** 若你要求只能用一套來同時處理 client state 和 server cache，選 Redux Toolkit＋RTK Query；但在這個需求描述下，我會避免因此把兩種狀態耦合。查閱日期：2026-12-04。