**推薦 Zustand。** 前提是 server state 交給 TanStack Query、表單交給 React Hook Form。照這個分工，真正剩下的 global state 很少，用不到 Redux Toolkit 的重量，也用不到 Jotai 的細粒度。

**為什麼 global state 會很少**

B2B 後台的 state 大多屬於下面兩類，兩類都不該放進 global store：

- **Server state**：列表、詳情、分頁、篩選結果。快取、失效、重新抓取、樂觀更新交給 TanStack Query；如果放進 store，等於自己重寫一套 cache。
- **表單 state**：交給 React Hook Form 加 Zod，作用範圍在頁面或元件內。

剩下的 global state 通常只有登入者與權限、tenant 或組織切換、UI 偏好（sidebar、主題、表格欄位設定）、跨頁的暫存狀態（批次選取、精靈流程）。這幾項加起來大約十來個 slice，用 Zustand 正合適。

**三者對比**

| | Zustand | Jotai | Redux Toolkit |
|---|---|---|---|
| 心智模型 | 多個小 store，用 selector 訂閱 | atom 由下往上組合 | 單一 store，透過 action 與 reducer 更新 |
| 樣板量 | 很少 | 很少 | 中等 |
| 適合的情境 | 少量、邊界清楚的 app state | 大量彼此衍生的細粒度 state（編輯器、畫布、複雜表單聯動） | 大團隊需要強制統一的 pattern、需要 action log 或 time-travel 稽核 |
| 跟 TanStack Query 搭配 | 自然 | 自然（也有 jotai-tanstack-query） | RTK Query 跟 TanStack Query 功能重疊，兩個只能擇一 |
| 測試、在 React 外存取 | `getState()` 直接用 | 需要另外建 store | 直接用 |

**什麼情況改選別的**

- **選 Redux Toolkit**：團隊人數多（大約 10 人以上）、成員流動率高，需要用框架強制統一寫法；或已經有 Redux 資產。這時連 server state 也統一改用 RTK Query，不要再混用 TanStack Query。
- **選 Jotai**：有少數頁面需要大量互相衍生的細粒度 state，例如動態表單 builder、規則引擎設定畫面。這種情況也可以只在那幾頁局部使用 Jotai，全域仍然用 Zustand。

**導入 Zustand 要先定的規則**

- 每個 domain 一個 store（`useAuthStore`、`useUiStore`），不做單一巨型 store。
- 元件一律透過 selector 取值，多欄位時搭配 `useShallow`，避免整個 store 被訂閱而造成多餘重新渲染。
- 用 lint 或 code review 擋下「把 API 回傳資料塞進 Zustand」的寫法。這是 Zustand 專案最常見的退化方式，最後會變成第二套 cache。

這個決定定案後建議寫進 `docs/decisions/`，三層分工（Query / Form / Zustand）也一起寫進去，之後新人才不會又把 server state 放回 store。