選 **Zustand**，但前提是 server state 交給 TanStack Query、表單交給 React Hook Form。這兩塊抽走後，80 頁後台剩下的 global state 通常只有登入者與權限、目前租戶、UI 偏好、跨頁 wizard 草稿，用不到更重的方案。

真正影響架構成敗的是 server state 放哪裡，不是這三選一。把 API 資料塞進任何一個 global store，都得自己處理快取失效、去重與 race condition。

| | 適合的情況 | 在這個專案的代價 |
|---|---|---|
| **Zustand** | global state 少、彼此獨立 | 沒有強制結構，需要自訂規範 |
| **Redux Toolkit** | 多人多團隊、需要強制一致的寫法與 action 追蹤；RTK Query 可一併處理 server state | 樣板較多；只為少量 client state 引入不划算 |
| **Jotai** | 大量細粒度、互相衍生的狀態，例如編輯器、試算表、畫布 | atom 容易散落，80 頁規模下較難追蹤誰依賴誰 |

Zustand 的弱點是太自由，建議一開始就定三條規則：

- 按領域拆 store（`useSessionStore`、`useUiPrefsStore`），不做單一大 store。
- 元件只能透過 selector 取值，禁止整包訂閱，用 lint 或封裝 hook 擋。
- API 回傳的資料不得寫入 store；列表的篩選、分頁、排序放 URL search params。

以下任一成立，我會改選 **Redux Toolkit + RTK Query**：

- 團隊已熟 Redux，或現有程式碼已有相當比例的 Redux。
- 多個小組同時開發，且難以靠 code review 維持慣例。
- 有複雜的跨模組 client 流程，需要 action log 除錯或稽核。

選 RTK 時就用 RTK Query 處理 server state，不要再疊 TanStack Query，否則會有兩套快取。