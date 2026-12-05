`useEffect` 的 cleanup 在三種情況下執行：

| 時機 | 說明 |
| --- | --- |
| deps 改變、effect 要重跑之前 | 先用上一輪 render 的 closure 跑 cleanup，再用新值跑 setup |
| component unmount | 跑最後一次 cleanup |
| 開發模式的 Strict Mode | mount 後會立刻多跑一輪 setup → cleanup → setup，用來檢查 cleanup 是否把 setup 的副作用完整還原 |

跟執行時機有關的細節：

- **在 commit 之後非同步執行**：`useEffect` 屬於 passive effect，cleanup 和 setup 通常在瀏覽器 paint 之後才跑。React 17 起，unmount 時的 cleanup 也改成非同步。如果需要在 paint 前同步清理，例如還原 DOM 量測結果，要改用 `useLayoutEffect`。
- **cleanup 讀到的是舊值**：cleanup 是上一輪 render 建立的 closure，讀到的是當時的 props 和 state。舉例來說，`useEffect(() => { subscribe(id); return () => unsubscribe(id) }, [id])` 裡，`id` 從 1 變成 2 時，cleanup 會正確地退訂 1。
- **空 deps `[]`**：只有 unmount 時會跑 cleanup，Strict Mode 開發環境下則多跑一次。
- **沒給 deps**：每次 render 後都會先跑 cleanup 再跑 setup。
- **`<Activity mode="hidden">`**：從 React 19.2 開始，子樹被隱藏時會跑 effect cleanup，但 state 會保留；切回 visible 時重新跑 setup。這代表 cleanup 不再等於「元件消失」，邏輯應該寫成對稱的 setup/teardown，不要假設 cleanup 之後元件就不會再出現。這一點是我憑記憶寫的，本次沒有去查官方文件確認。

有一種常見誤用是把 cleanup 當成「只在 unmount 時執行」的地方，然後在裡面做一次性的動作，例如送出 analytics 的離開事件。這樣在 deps 改變、Strict Mode 或 Activity 隱藏時都會被多次觸發。一次性的離開邏輯應該綁到更明確的生命週期事件，例如路由切換或 `pagehide`。