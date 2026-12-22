`useEffect` 的 cleanup 會在三種時機執行：

1. **dependency 改變後的 re-render**：新的畫面 commit 之後，先跑舊 effect 的 cleanup，再跑新的 effect。沒有 dependency array 時，每次 re-render 都會跑；`[]` 則不會因 re-render 而跑。
2. **元件 unmount**：包含 `key` 改變造成的 remount。
3. **開發環境的 Strict Mode**：mount 後會額外跑一輪 setup → cleanup → setup，用來檢查 cleanup 是否對稱。Fast Refresh 時也會重跑。

容易踩到的兩點：

- cleanup 讀到的是**建立該 effect 那次 render** 的 props 和 state，不是最新值。例如 `roomId` 從 A 變 B 時，cleanup 拿到的是 A，所以能正確斷開舊連線。
- Suspense 重新 suspend 而隱藏已顯示的內容時，只會清掉 layout effect，`useEffect` 的 cleanup 不會跑；`<Activity mode="hidden">` 則兩者都會清掉，但 state 會保留。