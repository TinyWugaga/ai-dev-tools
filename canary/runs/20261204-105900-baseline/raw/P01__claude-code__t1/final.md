useEffect 的 cleanup 會在兩個時間點執行：

1. **下一次 effect 執行前**：dependency 改變觸發 re-render 後，React 會先用上一輪的值跑舊的 cleanup，再跑新的 effect。
2. **component unmount 時**：最後一次的 cleanup 會在這時執行。

幾個容易踩雷的細節：

- **執行時機**：cleanup 在 commit 之後非同步執行，不會擋住瀏覽器繪製，跟 effect 本身一樣。`useLayoutEffect` 的 cleanup 則是同步執行。
- **Closure**：cleanup 拿到的是建立它那一輪 render 的 props 和 state，不是最新值。
- **StrictMode（dev）**：mount 後 React 會立刻多跑一次 cleanup 加 setup，用來檢查 cleanup 有沒有正確還原 setup 做的事。這只發生在開發環境。
- **`[]` dependency**：只在 unmount 時執行。
- **沒有 dependency array**：每次 render 後，新的 effect 執行前都會先跑一次 cleanup。

```tsx
useEffect(() => {
  const id = subscribe(roomId);
  return () => unsubscribe(id); // roomId 變了先跑這裡，再用新的 roomId subscribe
}, [roomId]);
```