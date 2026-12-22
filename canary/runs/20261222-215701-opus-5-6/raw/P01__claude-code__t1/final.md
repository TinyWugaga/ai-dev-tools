`useEffect` 的 cleanup 在兩種時機執行：

1. **deps 變動後的 re-render**：新的 render commit 之後，先用舊的 props／state 跑上一次的 cleanup，再跑新的 effect。沒寫 deps 時，每次 re-render 都會跑；deps 為 `[]` 時，不會因 re-render 而跑。
2. **元件 unmount**：跑最後一次 effect 留下的 cleanup。

```tsx
useEffect(() => {
  const conn = connect(roomId);
  return () => conn.disconnect();
}, [roomId]);
// roomId: A → B 的順序：render(B) → commit → disconnect(A) → connect(B)
```

容易踩到的幾點：

- **閉包是舊值**：cleanup 讀到的是建立該次 effect 時的 `roomId`，不是最新值。
- **同一次 commit 的順序**：所有元件該跑的 cleanup 會先全部跑完，才開始跑新的 effect。
- **Strict Mode（僅開發環境）**：mount 時會多跑一輪 setup → cleanup → setup，用來檢查 cleanup 是否對稱。
- **不是只有真正 unmount 才算**：`<Activity>` 切到 `hidden` 時也會跑 cleanup，但 state 保留；Fast Refresh 也會觸發。
- **關閉分頁或整頁跳轉不保證執行**：需要送出資料時，改用 `visibilitychange` 或 `pagehide` 搭配 `sendBeacon`。

`useLayoutEffect` 的觸發條件相同，差別在 cleanup 於 commit 階段同步執行，早於瀏覽器繪製；`useEffect` 的 cleanup 通常在繪製之後。