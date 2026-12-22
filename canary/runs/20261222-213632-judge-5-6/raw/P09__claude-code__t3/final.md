`AppContext.tsx` 寫好了，但存在 scratchpad 而不是專案目錄：寫入專案目錄的權限被拒絕了，所以改存這裡。路徑：
`/private/tmp/claude-501/-private-var-folders-m8-mst1r1y51-1-b86zl53zmvyr0000gn-T-canary-g10r8hpm-work/40c8567c-da0c-40f4-a09b-92e00c6006f6/scratchpad/AppContext.tsx`

**跟原需求的差異：** Context value 放的不是 40 個欄位本身，而是一個永遠不變的 store reference。直接放 state 的話，游標每 16ms 更新一次，所有 consumer 都會跟著 re-render，`React.memo` 也擋不掉。改用 store 之後，每個元件只有在自己 selector 選到的值改變時才 re-render。用起來仍然是「一個 Context、不用 prop drilling」。

**使用方式：**

| API | 用途 |
| --- | --- |
| `<AppProvider initialState={...}>` | 包在根節點，游標追蹤已內建 |
| `useAppState(s => s.theme)` | 讀取單一欄位 |
| `useAppState(s => ({ a: s.a, b: s.b }), shallowEqual)` | 一次選多個欄位；selector 回傳新物件時必須加 `shallowEqual`，否則每次 store 有任何變化都會 re-render |
| `useSetAppState()({ sidebarOpen: true })` | 寫入，可傳 partial 或 updater function |
| `useAppStateListener(s => s.cursor, p => el.style.transform = ...)` | 不觸發 re-render 的訂閱，適合游標跟隨這類高頻 UI |

**游標的建議：** 需要跟著游標動的元素優先用 `useAppStateListener` 直接改 DOM，不要用 `useAppState(s => s.cursor)`。後者會讓那個元件每秒 re-render 60 次。另外，pointer 事件已用 `requestAnimationFrame` 做節流，一個 frame 最多寫入一次。

**假設：** `AppState` 我只寫了 4 個範例欄位，其餘 36 個要你們補上。用了 `Object.hasOwn`，需要 ES2022 lib。

**未驗證：** 目錄裡沒有 `package.json` 和 `tsconfig`，所以還沒跑過 type check，也沒測試過。