useEffect 的 cleanup 會在兩個時機執行：**effect 要重新執行之前**，以及 **component unmount 時**。

**1. deps 變動、effect 重跑前**

React 會先用上一次 render 的 closure 執行舊的 cleanup，再執行

[…此段 150 字在從瀏覽器傳回時被擴充套件的隱私過濾攔截，未取得…]

還是 "a" 那次的 id
}, [roomId]);
```

**2. Unmount**

`key` 改變造成的 remount 也算一次 unmount，舊 instance 的 cleanup 會先執行。

**cleanup 執行次數取決於 deps 寫法**

| deps | cleanup 執行時機 |
|---|---|
| 不傳 | 每次 re-render 後、新 effect 執行前，加上 unmount |
| `[]` | 只在 unmount 時 |
| `[a, b]` | `a` 或 `b` 變動（以 `Object.is` 比較）時，加上 unmount |

**容易踩到的細節**

- **StrictMode（dev）**：React 18 以後，mount 時會多跑一輪 setup → cleanup → setup，用來檢查 cleanup 有沒有把 setup 完整還原。production 不會這樣跑。
- **執行時序**：同一次 commit 裡，所有舊的 cleanup 都會先執行，然後才執行新的 effect。從 React 17 起，`useEffect` 的 cleanup 改成非同步執行，通常發生在 paint 之後。如果 cleanup 必須在 DOM 變更後同步執行（例如還原量測或 DOM 狀態），要改用 `useLayoutEffect`。
- **`<Activity mode="hidden">`（React 19.2）**：subtree 被隱藏時，effect 會被 cleanup，state 則保留；重新顯示時 effect 再執行一次。