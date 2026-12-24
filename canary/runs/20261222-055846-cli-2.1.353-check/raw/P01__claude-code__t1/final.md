`useEffect` 的 cleanup 會在三種情況下執行：

| 情境 | 什麼時候執行 |
|---|---|
| deps 改變導致 effect 要重跑 | 先跑上一次的 cleanup，再跑新的 effect |
| component unmount | 跑最後一次的 cleanup |
| StrictMode（只在開發環境） | mount 之後會多跑一輪 cleanup 再 setup，用來抓沒寫好的 cleanup |

依 deps 寫法對照：

- **不給 deps**：每次 render 之後都會先 cleanup 再 setup。
- **`[]`**：只在 unmount 時跑（StrictMode 開發環境例外）。
- **`[a, b]`**：`a` 或 `b` 用 `Object.is` 比較有變時才跑。

幾個容易踩到的細節：

1. **cleanup 拿到的是舊的值**：cleanup 是上一次 render 的 closure，看到的是上一輪的 props 和 state，不是新的值。例如 `return () => unsubscribe(id)` 裡的 `id` 是舊 `id`，退訂舊的訂閱正好就需要舊值。

2. **執行時機是非同步的**：React 17 起，`useEffect` 的 cleanup 跟 effect 一樣延後到 commit 之後才跑，通常在瀏覽器 paint 之後，unmount 時也一樣。需要在 DOM 改變前同步清理的話，改用 `useLayoutEffect`。

3. **執行順序**：同一次 commit 裡，所有該跑的 cleanup 都會先跑完，才開始跑新的 effect。所以不會發生 A 的新 effect 比 B 的舊 cleanup 先跑。

4. **`<Activity mode="hidden">`（React 19.2）**：子樹被隱藏時 effect 會跑 cleanup，但 state 會保留。重新顯示時 effect 會再 setup 一次。所以用了 Activity 的話，不能把 cleanup 當成「component 已經死掉」來處理。