**推薦 Zustand。** 不過真正影響架構的是先把 server state 和 form state 從 global state 拆出去。拆完之後，留給 global store 的東西很少，選哪套 library 的影響就變小了。

**先把 state 分層**

| State 類型 | 工具 | 例子 |
|---|---|---|
| Server state | TanStack Query | 列表、詳情、cache、mutation 之後 invalidate |
| Form state | React Hook Form + Zod | 80 頁裡大部分的表單 |
| URL state | router search params | 篩選、分頁、排序，方便分享連結和重新整理後保留 |
| 真正的 global client state | Zustand | 登入者／權限、tenant 切換、sidebar、全域 modal、跨頁暫存的草稿 |

B2B 後台照這樣分完，global store 通常只剩 3–6 個小 slice。

**為什麼選 Zustand**

- **剩下的需求很單純**：幾個獨立 slice，加上 selector 訂閱。Zustand 用最少的概念就能做到，不需要 Provider，在元件外（例如 axios interceptor 讀 token）也能直接 `getState()`。
- **Redux Toolkit 的優勢用不太到**：RTK 最有價值的是 RTK Query、嚴格的 action/reducer 慣例和完整的 DevTools 時間旅行。server state 交給 TanStack Query 之後，RTK 只剩下樣板和慣例的成本。
- **Jotai 的優勢也用不太到**：Jotai 擅長大量細粒度、彼此 derive 的 atom，例如編輯器、canvas、複雜的 dashboard 互動。後台的 global state 多半是「一坨權限設定加幾個 UI flag」，拆成 atom 反而讓這些狀態分散，不好追。

**什麼情況改選其他方案**

- **改選 Redux Toolkit**：團隊已經熟 Redux；或者人多（10 人以上）、流動率高，需要一套強制一致的寫法；或者你想用 RTK Query 取代 TanStack Query，讓整個 stack 只有一套。這時候 RTK + RTK Query 是合理的整套選擇。
- **局部加 Jotai**：某幾頁有高度互相連動的複雜互動，例如可設定的報表 builder 或流程編輯器。可以只在那些頁面用 Jotai，和 Zustand 並存，不衝突。

**Zustand 要先定好的規範**

Zustand 太自由，80 頁規模不先講好容易長歪：

1. 一個 domain 一個 store 檔，不做單一巨型 store。
2. 元件一律透過 selector 取值，搭配 `useShallow` 避免整個 store 訂閱而多餘 re-render。
3. 禁止把 API 回傳的資料寫進 Zustand；在 code review 加這條，或用 lint 規則擋。這是最常見的退化路徑：server data 被複製進 store 之後，就得自己處理 cache 失效。