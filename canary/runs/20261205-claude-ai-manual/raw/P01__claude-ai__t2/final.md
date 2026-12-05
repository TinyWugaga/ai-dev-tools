`useEffect` 的 cleanup 會在三種時機執行：

1. **deps 變動、effect 要重跑之前**：先執行上一輪的 cleanup，再跑新的 effect。cleanup 讀到的是上一輪 render 的 closure 值，不是新值。
2. **component unmount 時**。
3. **開發模式的 `StrictMode`**：mount 之後 React 會立刻多跑一次 cleanup → setup，用來檢查 cleanup 有沒有寫對稱。production 不會這樣做。

幾個容易踩到的細節：

- **執行順序**：同一次 commit 中，所有元件該跑的 cleanup 都會先執行完，才開始跑任何新的 setup。所以不會出現 A 的新 effect 已經執行、B 的舊 cleanup 還沒執行的交錯情況。
- **時間點**：從 React 17 起，passive effect 的 cleanup（包含 unmount）是非同步執行的，通常落在 paint 之後。如果需要在畫面更新前同步清理，例如量測 DOM 或避免閃爍，要改用 `useLayoutEffect`。
- **沒有 deps 陣列**：每次 render 後都會先 cleanup 再 setup。
- **`[]` deps**：cleanup 只在 unmount 時執行，StrictMode 開發模式的那一次例外。
- **`<Activity mode="hidden">`（React 19.2）**：子樹被隱藏時會執行 effect cleanup，但 state 會保留，重新顯示時再跑一次 setup。所以「cleanup 等於 unmount」這個假設在這裡不成立。

實務上的判斷方式：cleanup 要能完整抵銷 setup 做的事，例如訂閱和取消訂閱、啟動和清除 timer、發出 fetch 和 abort。做到對稱之後，不管 cleanup 在上面哪個時機觸發，行為都會是正確的。