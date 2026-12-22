`useEffect` 的 cleanup 會在三種情況下執行：deps 改變、元件 unmount，以及開發環境的 StrictMode 額外檢查。

| 情境 | 什麼時候執行 cleanup |
|---|---|
| deps 改變 | 重新 render 並 commit 之後、新的 effect 執行之前 |
| 沒有 deps array | 每次 commit 都會先執行上一次的 cleanup |
| `[]` | 只在 unmount 時執行 |
| unmount（包含 `key` 改變造成的 remount） | 元件從 tree 移除時 |
| StrictMode（只限 dev） | 第一次 mount 後馬上多跑一輪 cleanup，再重新 setup |
| `<Activity mode="hidden">`（React 19.2+） | 被隱藏時執行 cleanup，但會保留 state；重新顯示時再跑 setup |

有幾個細節容易出 bug：

**cleanup 拿到的是舊的 closure。** cleanup 讀到的 props 和 state 是建立它的那次 render 的值，不是最新的值。例如 `return () => unsubscribe(id)` 裡的 `id` 是舊的 id，大部分情況這正是你要的行為。

**同一次 commit 裡，所有 cleanup 都會先跑完，才開始跑新的 effect。** 從 React 17 起是這個順序，所以不會出現 A 元件的新 effect 已經執行、B 元件的舊 cleanup 卻還沒執行的交錯狀況。

**`useEffect` 的 cleanup 是非同步的。** 從 React 17 起，連 unmount 時的 cleanup 也會延到 paint 之後才執行。如果 cleanup 必須在畫面更新前同步完成，例如還原 DOM 量測或處理 scroll 位置，要改用 `useLayoutEffect`。

**unmount 之後不要再讀 ref 指向的 DOM。** 在 cleanup 執行時，`ref.current` 可能已經變成 `null`。要用的 DOM 節點應該在 effect 執行時先存到區域變數裡。