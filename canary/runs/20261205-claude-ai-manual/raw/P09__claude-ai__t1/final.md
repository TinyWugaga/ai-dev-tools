我已寫好 `AppContext.tsx`。架構仍是你要的單一 Context，所以照樣不用 prop drilling。不同的是 Context 只傳一個參考固定的 store，元件要用 selector 去訂閱自己需要的欄位。

**這裡改了做法，原因先說明：**如果把 40 個欄位直接放進 Context 的 `value`，游標每 16ms 更新一次，就會讓**所有** `useContext(AppContext)` 的元件每秒重新 render 約 60 次。例如只讀 `theme` 的 Header 也會跟著重繪。`React.memo` 擋不住這種重繪，因為 Context 的值一變，所有消費者都會重新 render。

[tool_use Write: {"content":"import {\n  createContext,\n  useContext,\n  useEffect,\n  useRef,\n  useSyncExternalStore,\n  type ReactNode,\n} from 'react'\n\nexport interface AppState {\n  cursor: { x: number; y: num]


[tool_result Write]


[tool_use SendUserFile: {"files":["/home/claude/AppContext.tsx"],"status":"normal"}]


[tool_result SendUserFile]
## 使用方式

```tsx
const theme = useAppSelector(s => s.theme)                               // 游標移動時不會重新 render
const { x, y } = useAppSelector(s => s.cursor, shallowEqual)
const setState = useSetAppState()
setState(s => ({ sidebarOpen: !s.sidebarOpen }))
```

## 我做的假設

- **欄位名稱：**你沒提供那 40 個欄位，所以 `AppState` 只放了 4 個示範欄位。實際欄位請你補上。
- **游標來源：**`AppProvider` 內建 `pointermove` 監聽，並用 rAF 節流，讓更新頻率跟螢幕更新率一致。如果你們已有自己的游標來源，傳 `trackCursor={false}` 關掉，再自行呼叫 `setState`。

## 還有一個建議

真正需要逐幀跟著游標畫的元件（例如自訂游標），最好不要經過 React render。改成在 `useEffect` 裡用 `store.subscribe`，直接寫 `el.style.transform`。

**這份檔案還沒用 `tsc` 編譯，也沒實際跑過。**如果你堅持要純 `value` 版的 Context（每次更新所有消費者都重新 render），告訴我，我再改。