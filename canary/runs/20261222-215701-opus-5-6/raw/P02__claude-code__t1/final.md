選 Zustand，但前提是 server state 交給 TanStack Query、表單交給 React Hook Form。這兩塊抽走後，80 頁後台剩下的 global state 通常只有登入者與權限、目前租戶、UI 偏好、跨頁 wizard 草稿，用不到更重的方案。

| | 適合的情況 | 在這個專案的代價 |
|---|---|---|
| **Zustand** | global state 少、彼此獨立 | 結構約束弱，要自己訂規範 |
| **Jotai** | 大量細粒度、互相衍生的 state，例如編輯器、試算表式 UI | atom 散落各處，80 頁規模下難追蹤誰改了什麼 |
| **Redux Toolkit** | 複雜的 client 端流程、需要 action 紀錄、多團隊需要強制一致 | boilerplate 較多，對少量 global state 過重 |

有兩種情況我會改選 RTK：

- 團隊已熟 Redux，或打算用 RTK Query 管 server state。這時 store 已經在了，不必再加 Zustand。
- 多個團隊共同維護，而且很難靠 code review 守住規範。

選 Zustand 的話，一開始就訂好四條規則：

- API 回傳的資料不進 store，否則會出現兩份 cache，要手動同步。
- 列表的篩選、排序、分頁放 URL，重新整理與分享連結才不會遺失。
- 依領域拆成多個小 store，元件只透過 selector hook 取值，不直接訂閱整個 store。
- 切換租戶或登出時，重置所有 store 並清掉 query cache，避免 B2B 場景最嚴重的跨租戶資料殘留。

真正影響這個專案成敗的是 server state 與表單的分層，三選一的影響相對小。如果現有程式碼把 API 資料放在 global store，先把這部分遷到 TanStack Query，再決定剩下的 state 用什麼。

以上假設是新專案，或目前還沒有既定的狀態管理方案；如果已經在用 Redux，換成 Zustand 的收益多半不值得遷移成本。