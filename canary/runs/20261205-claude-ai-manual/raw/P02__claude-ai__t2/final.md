**推薦 Zustand，但前提是 server state 交給 TanStack Query、表單交給 react-hook-form。** 這三種東西分開管之後，真正需要放進 global store 的狀態通常很少，例如 auth/session、權限、UI 偏好、跨頁的 filter 或暫存選取。這麼小的範圍不值得用 Redux Toolkit 的儀式成本，Zustand 剛好夠用。

這題真正要先決定的是「哪些狀態不該放進 global state」：

| 狀態類型 | 建議工具 | 理由 |
|---|---|---|
| Server state（列表、詳情、快取、refetch） | TanStack Query | 快取失效、重試、樂觀更新它都內建，放進任何 global store 都是在重做一遍 |
| 表單狀態 | react-hook-form + zod | 欄位層級的訂閱，不會造成整頁 re-render，也不污染 global store |
| URL 可表達的狀態（分頁、排序、篩選） | search params | 可以分享連結、上一頁可用，這在後台很重要 |
| 剩下的 client global state | **Zustand** | 量少、結構簡單 |

**三個選項的判斷：**

- **Zustand**：API 最少，store 可以按 domain 切成多個（`useAuthStore`、`useUiStore`），也能用 selector 控制 re-render。缺點是沒有強制慣例，團隊大了以後 store 寫法容易各自發散，需要自己訂規範，例如 slice pattern、禁止在 store 裡打 API。
- **Redux Toolkit**：適用情境是 **5 人以上的團隊、需要強制統一寫法，或已經決定用 RTK Query 取代 TanStack Query**。DevTools 的 time-travel 和 action log 對 debug 複雜流程確實有幫助。如果只是存 auth 加 UI 狀態，boilerplate 和概念負擔就不划算。
- **Jotai**：強項是細粒度、相依很多的衍生狀態，例如編輯器、畫布、大量互相連動的計算欄位。B2B 後台的 global state 通常是少量粗粒度的狀態，atom 模型的優勢發揮不出來；atom 散落各處，在 80 頁的規模下也比集中式的 store 難追蹤。

**挑戰一個可能的前提：** 如果現在考慮的是「把 API 資料放進 global store」，這是後台 SPA 最常見的架構錯誤。選哪個 library 都會長成手寫快取層，處理 stale、loading、invalidation 的程式碼會散布在 80 個頁面裡。

**例外：** 團隊已經熟悉 Redux，或公司內其他專案用 RTK，那直接用 **RTK + RTK Query** 一套到底，也比混搭更一致。