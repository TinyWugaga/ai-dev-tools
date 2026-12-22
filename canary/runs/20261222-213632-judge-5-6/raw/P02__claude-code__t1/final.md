**推薦 Zustand，但前提是 server state 交給 TanStack Query、表單交給 React Hook Form。** 這樣分工之後，真正需要放進 global state 的東西很少，用 Redux Toolkit 的樣板和結構換不到對等的價值。

### 先切分 state，選型問題就小了

| State 類型 | 這類 B2B 後台的例子 | 放哪裡 |
|---|---|---|
| Server state | 列表、詳情、下拉選項、權限資料 | TanStack Query（cache、invalidation、樂觀更新） |
| Form state | 80 頁裡大部分的表單 | React Hook Form + zod，留在頁面內 |
| URL state | 篩選、分頁、排序、tab | search params（可分享、重新整理後還在） |
| 真正的 global client state | 登入者、當前 tenant、sidebar 收合、全域 modal、使用者偏好 | **Zustand** |

切完之後，第四類通常只剩 3～6 個 store。

### 三個選項的取捨

- **Zustand**：store 和 selector 的寫法很直白，可以在 React 外讀寫（axios interceptor 讀 token、登出時清空 store 都方便），middleware 也夠用（persist、devtools）。缺點是沒有強制結構，store 劃分和 action 命名規範要團隊自己訂。
- **Redux Toolkit**：只有在你打算用 **RTK Query 取代 TanStack Query** 時才值得選。好處是 server state 和 client state 統一在一套工具裡、一套 devtools，對大團隊、人員流動高、需要強約束的情境有價值。代價是 slice、action、middleware 這一層的心智負擔，而這些負擔落在一塊已經很小的 client state 上。
- **Jotai**：強項是細粒度、彼此有衍生關係的 atom，例如複雜編輯器、圖表互動、大量互相依賴的 UI 狀態。拿來放 app 層級的 auth、tenant 也能用，但 atom 散在各處，80 頁規模下容易變成找不到狀態從哪裡改的。它適合以後在特定複雜頁面局部引入，不適合當整個 app 的骨幹。

### 我會改選別的情況

- **團隊已經熟 RTK、想要統一工具、能接受 RTK Query 的 API 風格**：選 RTK + RTK Query，一致性的價值大於 Zustand 的輕量。
- **有幾頁是高互動編輯器**（例如流程設計器、報表拖拉）：主架構仍用 Zustand，在那幾頁局部用 Jotai，或用 Zustand 的 scoped store（以 context 注入）。

最容易出問題的不是選錯 library，而是把 API 資料複製進 global store。一旦這麼做，你就得自己處理 cache invalidation 和 stale data。建議在選型的同時寫一條 ESLint rule（例如 `no-restricted-imports`）或寫進 ADR，明確禁止 global store 存放 server response。