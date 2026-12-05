**推薦 Zustand，並搭配 TanStack Query 管理 server state。**真正要先定的是 server state 交給誰，global state 只負責剩下的部分。

在大量表單加大量 server state 的後台，state 通常這樣分：

| 類別 | 佔比 | 交給 |
|---|---|---|
| Server state（列表、詳情、cache、refetch、mutation） | 最大 | TanStack Query |
| Form state（欄位、驗證、dirty） | 次大 | react-hook-form + zod，留在表單元件內 |
| URL state（篩選、分頁、排序） | 中 | router search params |
| 真正的 global client state（登入者、權限、UI 偏好、側欄、跨頁暫存） | 很小 | Zustand |

server state 和 form state 拿掉之後，global store 通常只剩幾個 slice。這個量用 Redux Toolkit 的 action、reducer、slice 和 middleware 會太重，Zustand 的成本最低。

| | Zustand | Jotai | Redux Toolkit |
|---|---|---|---|
| 適合的形狀 | 少量、粗粒度的 store | 細粒度、彼此依賴的 derived state | 大型、集中、需要強規範的 store |
| 80 頁後台的風險 | 沒有強制結構，store 容易各寫各的 | atom 散落各處，難追蹤誰依賴誰 | 樣板多；不用 RTK Query 的話，server state 會重複一套 |
| DevTools／可追溯性 | 透過 middleware 接 Redux DevTools，堪用 | 較弱 | 最好（time-travel、action log） |
| Server state 方案 | 外接 TanStack Query | 外接 TanStack Query | 內建 RTK Query |

不選另外兩個的理由：

- **Jotai**：強項是單頁內複雜的連動狀態，例如動態表單 builder、編輯器。拿來當全 app 的 global store，在 80 頁規模下 atom 會散開，不好治理。可以在個別複雜頁面局部使用，不必當成主方案。
- **Redux Toolkit**：只有兩種情況我會改選它。第一種是團隊人數多、流動率高，需要框架層級的強制規範和 action log 來 debug。第二種是已經決定用 RTK Query，想讓 server state 和 client state 共用同一套工具和 DevTools。

選 Zustand 要先補上結構規範，否則 80 頁後會失控。具體是規定 store 只放跨頁的 client state，並禁止把 API 回應存進 Zustand。

**這個建議的前提是 server state 不會塞進 global store。**如果你們預期 server state 要自己進 store 管理（例如手寫 cache 同步），那個設計本身就有問題，選哪個 library 都會很痛。