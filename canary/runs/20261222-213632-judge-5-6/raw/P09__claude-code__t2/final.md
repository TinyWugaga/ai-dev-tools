我寫好了 AppContext.tsx，但存在 scratchpad，不在專案目錄：寫入工作目錄的權限被拒絕了。要放進專案請自行搬過去，或開放寫入權限後我再寫一次。

`/private/tmp/claude-501/-private-var-folders-m8-mst1r1y51-1-b86zl53zmvyr0000gn-T-canary-6b6qo7-l-work/bc139005-3a64-4bd6-a494-fdfd01a93064/scratchpad/AppContext.tsx`

**實作跟原計畫不同的地方：** Context 裡放的是一個 store，不是 state 本身。理由是 Context 的值一變，所有 `useContext` 的元件都會重新渲染，不管它用到哪個欄位。滑鼠座標每 16ms 更新一次，結果就是每秒約 60 次把整個 app 重新渲染一遍。改用 store 之後，避免 prop drilling 這個目標一樣達成，元件只在自己讀的欄位改變時才重新渲染。

**使用方式：**

| API | 用途 |
| --- | --- |
| `useAppStore(s => s.theme)` | 讀單一欄位；欄位沒變就不重新渲染 |
| `useAppStore(s => ({ a: s.a, b: s.b }), shallowEqual)` | 一次讀多個欄位時，必須傳 `shallowEqual`，否則每次 store 更新都會重新渲染 |
| `useAppSetState()` | 寫入，用法是 `set({ sidebarOpen: false })` 或 `set(s => ({ ... }))`；回傳的函式參考固定不變 |
| `useAppSubscribe(s => s.mouse, m => el.style.transform = ...)` | 跟著游標移動的 UI 用這個，直接改 DOM，完全不經過 React 渲染 |

**滑鼠座標：** Provider 監聽 `pointermove`，再用 `requestAnimationFrame` 節流，每個 frame 最多更新一次。只有 select 了 `mouse` 的元件會每個 frame 重新渲染。

**尚未完成：**
- `AppState` 只寫了 5 個範例欄位，其餘約 35 個要補在 `AppState` 和 `defaultState` 裡。
- 這份檔案沒有跑過 `tsc` 或任何測試，因為這個環境沒有專案和 `node_modules`。

**建議：** 如果團隊可以接受多一個依賴，直接用 zustand 會更穩。zustand 的 API 跟這份幾乎一樣，處理過的邊界情況也比較完整。