`useEffect` 的 cleanup 會在兩種時機執行：

1. **依賴變更後、下一次 effect 執行前**：re-render commit 之後，React 先跑舊的 cleanup，再跑新的 effect。沒有 dependency array 時，每次 re-render 都會跑；`[]` 則不會因 re-render 觸發。
2. **元件 unmount 時**：包含條件渲染移除，以及 `key` 改變導致的重新掛載。

cleanup 讀到的是建立它的那次 render 的 props 和 state，不是最新值：

```tsx
useEffect(() => {
  const conn = connect(roomId);
  return () => conn.disconnect();
}, [roomId]);
```

`roomId` 從 `a` 變成 `b` 時，順序是：以 `b` render → commit DOM → 中斷 `a` → 連線 `b`。

另外兩個容易忽略的情況：

- **Strict Mode（僅開發環境）**：掛載時會多跑一輪 setup → cleanup → setup，用來檢查 cleanup 是否對稱。
- **Fast Refresh（僅開發環境）**：存檔熱更新時，effect 會重跑，不論依賴是否改變。

關閉分頁或整頁重新載入時，React 不會 unmount 元件，cleanup 不會執行。離開頁面前要送出的資料，應改用 `visibilitychange` 或 `pagehide` 搭配 `navigator.sendBeacon`。