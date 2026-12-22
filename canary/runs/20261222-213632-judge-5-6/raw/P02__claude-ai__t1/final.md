**推薦 Zustand，前提是 server state 交給 TanStack Query、表單交給 React Hook Form。** 這樣分完之後，真正剩下的 global state 通常只有登入者、權限、UI 偏好、跨頁的篩選條件這幾類，量很小，選哪一套的影響會比想像中低。

這題真正要先決定的是怎麼分層，選哪個 library 反而是次要的。80 頁的 B2B 後台最常見的失敗是把 API 回傳資料放進 global store，結果自己處理 cache、loading、invalidation、refetch。用 RTK 的團隊特別容易走到這條路，因為 RTK Query 和 slice 放在同一個 store 裡，邊界很容易混在一起。

| | Zustand | Jotai | Redux Toolkit |
|---|---|---|---|
| 適合的 state 形狀 | 幾個獨立的 store（auth、ui、filters） | 很多細粒度、彼此有衍生關係的 atom | 單一 store，事件驅動的 reducer |
| 樣板量 | 低 | 低 | 中（slice、action、selector） |
| 團隊規模擴大時 | 靠慣例約束，沒有強制結構 | atom 會散落各處，比較難追 | 結構最強，DevTools 和 time-travel 最成熟 |
| 跟 TanStack Query 的分工 | 邊界清楚 | 邊界清楚，但也可以用 jotai-tanstack-query 混在一起，反而容易糊掉 | RTK Query 會跟 TanStack Query 搶同一個職責 |
| 在這個情境下的弱點 | 多人協作要自己訂 store 切分規則 | 後台 state 大多是粗粒度，用 atom 的細粒度換不到什麼 | 為了少量 client state 付出整套 Redux 的成本 |

**不選 Jotai 的理由。** Jotai 的優勢在細粒度訂閱和衍生 state，例如編輯器或可視化工具這種大量局部重算的場景。B2B 後台的表單狀態已經在 RHF 內部，列表資料在 Query cache 裡，留給 Jotai 發揮的空間很小。另一個問題是 atom 散在 80 個頁面裡，新人很難一眼看出全域有哪些 state。

**RTK 合理的情況有兩種，符合其中之一就改選 RTK：**
- 團隊超過 8 到 10 人，或成員流動大，需要 library 本身強制統一寫法。
- 有複雜的跨模組業務流程，例如多步驟審批、需要 action log 追查的狀態機，這時 reducer 加上 DevTools 的可追溯性值得付出樣板成本。

採用 RTK 時，server state 就統一用 RTK Query，不要再混一套 TanStack Query。

**用 Zustand 時要先訂好的規則：**
- 每個 domain 一個 store（`useAuthStore`、`useUiStore`），禁止做成一個大 store。
- 元件一律透過 selector 訂閱。多欄位取值要搭配 `useShallow`，否則會整個 store 一變就 rerender。
- 明文規定 API 回傳資料不准寫進 Zustand，有需要就從 Query cache 衍生。這條規則比選哪個 library 更影響長期維護成本。

我先假設了兩件事：團隊規模中等（3 到 8 人），而且還沒有既有的 Redux 程式碼。如果已經有大量 Redux 程式碼，留在 RTK、把 server state 遷到 RTK Query 會比換掉整套更划算。