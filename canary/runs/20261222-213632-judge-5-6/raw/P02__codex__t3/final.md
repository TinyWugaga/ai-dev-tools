**若目前沒有既定的 server-state library，我會選 Redux Toolkit，並用 RTK Query 管 server state。** 80 個頁面本身不是選 Redux 的理由；大量跨頁資料、mutation、cache invalidation，以及團隊需要一致規範與可追蹤更新，才是這個選擇的理由。RTK Query 提供 cache、request lifecycle、去重與 invalidation；這些資料應由 query cache 管理，而不是另存一份在一般 global store。[RTK Query 文件](https://redux.js.org/toolkit/rtk-query/overview)（查閱日期：2026-12-10）

- **Redux Toolkit＋RTK Query：** 適合想把資料抓取、快取與 mutation 流程統一管理的團隊。代價是要接受 endpoint、tag invalidation 等一套明確約定；官方也將 Redux Toolkit 列為 Redux 的建議用法。[Redux Toolkit 指南](https://redux.js.org/introduction/getting-started)
- **Zustand：** 若專案已用 TanStack Query 等工具處理 server state，我會選 Zustand 放少量跨頁 client state，例如使用者偏好、跨頁工作流程狀態或全域面板狀態。若沒有獨立 query layer，Zustand 的 store 不會替你提供完整的 server cache 策略。
- **Jotai：** 適合 UI state 由許多細粒度、彼此衍生的狀態組成，例如複雜篩選器或互動式工作區。它支援 async atoms，但我不會只因為有 server state，就把它當成預設的資料快取方案。[Jotai async 文件](https://jotai.org/docs/guides/async)

表單欄位與驗證狀態留在表單層（例如 React Hook Form），提交後再更新 query cache；不要把 80 個頁面的表單欄位全塞進 global state。若專案**已經**採用 TanStack Query，我的推薦會改成 **TanStack Query＋Zustand**，避免為了選 Redux 而重複建立 server cache。