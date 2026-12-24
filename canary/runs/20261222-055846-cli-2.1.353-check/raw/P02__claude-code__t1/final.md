**我推薦 Zustand。** 前提是 server state 交給 TanStack Query、表單交給 React Hook Form（或同類工具）。這兩塊分出去之後，真正剩下的 global state 通常只有 auth／當前使用者、權限、tenant 切換、UI 偏好（sidebar、主題）、跨頁暫存的篩選條件。這些量小、結構扁平，用 Zustand 最省事。

選擇的重點其實不在三個庫之間，而在 global store 裡不能放 server state。80 頁的 B2B 後台最常見的失敗模式是把 API 回應塞進 store，再自己處理 loading、cache 與 invalidation，到最後 store 變成手寫的 cache 層。這件事一旦做錯，選哪個庫都救不了。

| | Zustand | Jotai | Redux Toolkit |
|---|---|---|---|
| 適合的剩餘 state 形狀 | 少量、扁平、按 domain 切 slice | 大量細粒度、彼此衍生的 state | 大量、複雜、需要嚴格事件流 |
| 樣板與心智負擔 | 最低 | 低，但 atom 散落後難追蹤 | 最高 |
| 團隊規模擴張時的約束力 | 弱，要靠自訂慣例 | 弱 | 強，結構本身就是規範 |
| DevTools／時間旅行 | 可用（透過 middleware） | 有，但較陽春 | 最完整 |
| Server state | 交給 TanStack Query | 交給 TanStack Query | 可用 RTK Query 一起管 |

**改選 Redux Toolkit 的條件**：團隊超過約 8～10 人、成員流動大，需要框架本身強制一致寫法；或者決定用 RTK Query 而不是 TanStack Query，讓 server state 與 client state 留在同一套工具鏈。這時 RTK 的樣板成本換到的是可預期性，值得付。

**Jotai 不適合這個情境**：Jotai 的強項是大量互相衍生的細粒度 state，例如編輯器、畫布、複雜的動態表單引擎。一般 B2B 後台的 global state 沒那麼多，atom 分散在各處反而會讓 80 頁的專案更難追蹤資料從哪裡來。

選 Zustand 時要補上它約束力弱的缺點，有三件事：

- 每個 domain 一個 store（`useAuthStore`、`useUiStore`），不要做成一個大 store。
- 只對外 export selector hook，不 export 整個 store，避免元件訂閱整包資料造成多餘 re-render。
- 用 lint rule 或 code review 規則禁止把 API 回應寫進 Zustand。

這三條沒做到，Zustand 在 80 頁的規模下會比 RTK 更快變亂。