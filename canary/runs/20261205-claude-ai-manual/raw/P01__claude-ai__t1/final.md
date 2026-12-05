`useEffect` 的 cleanup 會在兩個時機執行：effect 下次重跑之前，以及 component unmount 時。

| deps | cleanup 執行時機 |
|---|---|
| 不傳 deps | 每次 re-render 後、新 effect 執行前，加上 unmount |
| `[]` | 只在 unmount |
| `[a, b]` | `a` 或 `b` 改變時，在新 effect 執行前，加上 unmount |

有三個細節容易踩坑：

- **讀到的是舊值**：cleanup 用的是建立它那次 render 的 closure。所以 `a` 從 1 變成 2 時，cleanup 讀到的 `a` 仍然是 1。
- **執行順序**：新的 render commit 到 DOM 之後，React 先跑舊 effect 的 cleanup，再跑新 effect。cleanup 不會在 render 階段執行。React 17 之後，`useEffect` 的 cleanup 也改成在 commit 之後非同步執行，所以 cleanup 執行時 DOM 已經更新。需要在 DOM 變更前同步清理，要改用 `useLayoutEffect`。
- **StrictMode（只在 dev）**：mount 時會多跑一輪 setup → cleanup → setup，用來檢查 cleanup 有沒有把 setup 做的事完整復原。