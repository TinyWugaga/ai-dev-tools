**我會選 Zustand，並把 server state 與表單狀態各自留在適合的層。** 80 個頁面本身不足以構成選 Redux Toolkit 的理由；真正需要的是跨頁共用的 client state。

| 選擇 | 適合的情況 | 對這個 SPA 的判斷 |
|---|---|---|
| **Zustand** | 少量跨頁 client state，想用輕量、低樣板的 store | **推薦**。可放目前租戶、跨頁篩選條件、UI 偏好、跨步驟流程狀態。官方定位是小巧、可擴充的 state manager，支援 selector 訂閱。[Zustand 文件](https://zustand.docs.pmnd.rs/learn/getting-started/introduction) |
| **Redux Toolkit** | 多個功能域需要明確 action 流程、可追蹤的更新，或團隊需要一致的 store 規範 | 若有大量跨功能流程、複雜副作用或強需求追蹤每次狀態變更，再選它。RTK 已把 store、reducer、async logic 和 RTK Query 整合好。[Redux Toolkit 使用指南](https://redux.js.org/toolkit/usage/usage-guide/) |
| **Jotai** | 狀態天然由許多可組合、彼此依賴的原子值構成 | 若產品有大量互相推導的細粒度狀態，例如複雜編輯器或動態工作區，可優先考慮；一般後台的跨頁狀態不一定值得採用 atom 模型。[Jotai 文件](https://jotai.org/docs) |

建議的狀態邊界：

- **API 資料與快取**：用 TanStack Query 或 RTK Query 管理，不要複製進 Zustand。TanStack Query 的文件也明確區分 server state 與 client state。[TanStack Query 文件](https://tanstack.com/query/latest/docs/framework/react/guides/does-this-replace-client-state)
- **表單欄位、驗證與送出狀態**：留在表單本身；只有跨路由保存的草稿或多步驟流程才提升到共享 store。
- **Zustand**：集中真正跨頁共享的 client state，依功能域拆 store，避免變成第二份 API cache。

若你們已經大量使用 Redux，或確定需要 action 層級的追蹤與規範，則選 **Redux Toolkit**；否則我會從 **Zustand + server-state cache + 表單局部狀態** 開始。查閱官方文件日期：2026-12-10。