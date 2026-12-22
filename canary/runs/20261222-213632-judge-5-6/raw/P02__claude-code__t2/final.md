**推薦 Zustand，搭配 TanStack Query 管 server state、React Hook Form 管表單 state。** 這個組合的前提是：三種 state 分開管，global store 只放真正屬於 client 的東西。

比選哪個 store 更重要的是這個前提。B2B 後台的 state 拆開來看，大致是這樣：

| State 類型 | 佔比 | 該放哪 |
|---|---|---|
| Server state（列表、詳情、cache、refetch、optimistic update） | 最大宗 | TanStack Query |
| 表單 state（欄位值、驗證、dirty） | 大量，但都屬於單一頁面 | React Hook Form，不進 global |
| 真正的 global client state（登入者、權限、租戶切換、UI 偏好、跨頁的篩選條件） | 很少 | Zustand |

server state 和表單都抽走之後，global store 通常只剩 3～6 個 slice。到這個規模，RTK 的 action、reducer、slice 儀式是純成本。Jotai 的 atom 粒度優勢也用不上。

**為什麼不選 Redux Toolkit**

只有兩種情況 RTK 才划算：
- 團隊想用 RTK Query 取代 TanStack Query，讓 server state 和 client state 走同一套 devtools 跟心智模型。
- 團隊人數多（10 人以上）、流動率高，需要框架強制統一寫法。

RTK Query 的 cache 是 endpoint/tag 式的 invalidation，在大量 CRUD 的後台會比 TanStack Query 的 query key 囉嗦一些。所以除非已經有 Redux 包袱，否則不值得。

**為什麼不選 Jotai**

Jotai 適合大量細粒度、彼此衍生的 state，例如表單建構器、圖表編輯器、試算表類 UI。後台的 global state 大多是幾個獨立的大塊，用 atom 拆反而會讓 state 散落在各處，80 頁的專案很難追。例外是某個頁面內部有複雜的衍生 state：可以在那個頁面局部用 Jotai，和 Zustand 並存沒有問題。

**導入 Zustand 要先定的規則**

- 每個 domain 一個 store（`useAuthStore`、`useTenantStore`），不要做成單一大 store 加 slice pattern。
- 一律用 selector 讀取（`useStore(s => s.x)`）。多值讀取時用 `useShallow`，避免整個 store 變動就 rerender。
- 用 lint 或 code review 擋掉「把 API 回應存進 Zustand」。後台最常見的腐化，就是 server data 被複製一份進 global store，然後和 Query cache 不同步。

建議把「server state 不得進 global store」寫成 `docs/decisions/` 裡的一則 ADR。選哪個 library 之後都還能換，但這條邊界一旦破了，就很難收回來。