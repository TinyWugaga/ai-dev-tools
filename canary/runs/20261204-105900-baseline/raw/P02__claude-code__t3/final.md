**推薦 Zustand，前提是 server state 交給 TanStack Query，表單交給 React Hook Form。** 這樣分工之後，真正需要放進 global state 的東西很少，用 Zustand 最輕，負擔也最低。

## 為什麼 global state 會很少

B2B 後台大部分的 state 其實是 server state，例如列表、詳情、分頁、篩選結果、cache 與 invalidation。這些交給 TanStack Query 處理最合適。表單 state 的生命週期跟頁面綁在一起，交給 React Hook Form 或其他表單庫就好，不該放進 global store。

剩下的 global state 通常只有幾種：
- 目前使用者、權限與 tenant
- UI 偏好，例如側欄收合、主題、表格欄位設定
- 少數跨頁流程，例如批次操作時的選取清單、多步驟 wizard

這些用 Zustand 加上 `persist` middleware 就夠了。整個專案可能只需要 3–6 個 store。

## 三個選項的取捨

| | Zustand | Jotai | Redux Toolkit |
|---|---|---|---|
| 適合的 state 形狀 | 少量、粗粒度的 global state | 大量細粒度、彼此有衍生關係的 state | 大量、事件驅動、需要追蹤的 state |
| 樣板程式碼 | 極少 | 少 | 中等，slice 與 action 有固定儀式 |
| 跟 TanStack Query 搭配 | 職責乾淨分開 | 可以，但 atom 跟 query 容易重疊 | 會跟 RTK Query 的定位衝突，等於二選一 |
| 多人協作時的約束 | 弱，需要自訂規範 | 弱，atom 容易散落各處 | 強，結構一致 |
| DevTools 與 time-travel | 透過 middleware 使用 Redux DevTools | 有，但較陽春 | 最完整 |

## 什麼時候不選 Zustand

- **選 Redux Toolkit 的情況：** 團隊已經熟 Redux，或想用 RTK Query 統一處理 server state；或是協作人數多，需要框架本身強制結構。這種情況下，RTK 的規範性比輕量更值錢。不過如果 server state 已經決定用 TanStack Query，再搭 RTK 會變成兩套觀念並存，我不建議。
- **選 Jotai 的情況：** 某些頁面有高度互動、彼此相依的細粒度 state，例如規則編輯器、流程設計器、可編輯的試算表。這種情況可以只在那個 feature 局部使用 Jotai，用 `Provider` 隔離 scope，不必拿它當全站方案。

## 用 Zustand 時要自己補的規範

Zustand 沒有強制結構，80 頁的規模要先把規則定好，不然會長出很多零散的 store：

- store 依 domain 切分，不做一個大 store，也不做每頁一個 store。
- 元件一律透過 selector 取值，避免直接訂閱整個 store 造成多餘的 re-render。
- 禁止把 API 回應複製進 Zustand。這條最重要，違反它就會出現兩份資料來源不一致的 bug。

如果這個選型定案，建議寫進專案的 `docs/decisions/`，尤其是「server state 不進 store」那條，要成為團隊共識才守得住。