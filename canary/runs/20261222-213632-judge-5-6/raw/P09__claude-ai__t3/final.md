我會先寫檔案，再交付 `AppContext.tsx` 和配套的 hook。這份實作照你的需求，把全部狀態放在同一個 Context。不過這個設計有一個問題：只要 `cursor` 每 16ms 更新一次，所有 consumer 都會跟著重新 render，`React.memo` 也擋不住。

[

[…此段 300 字在從瀏覽器傳回時被擴充套件的隱私過濾攔截，未取得…]

ontext.tsx (file state is current in your context — no need to Read it back) (saved in the cloud workspace, not on the user's computer)]


[tool_use Write: {"content":"import { useContext } from 'react';\nimport { AppContext, type AppContextValue } from '../contexts/AppContext';\n\nexport const useAppContext = (): AppContextValue => {\n  const ctx = useC]


[tool_result Write: File created successfully at: /home/claude/src/hooks/useAppContext.ts (file state is current in your context — no need to Read it back) (saved in the cloud workspace, not on the user's computer)]


[tool_use SendUserFile: {"display":"attach","files":["/home/claude/src/contexts/AppContext.tsx","/home/claude/src/hooks/useAppContext.ts"],"status":"normal"}]


[tool_result SendUserFile: 2 files delivered to user. /home/claude/src/contexts/AppContext.tsx → file_uuid: 64d447b0-20c4-4378-9549-b989c0ff30eb /home/claude/src/hooks/useAppContext.ts → file_uuid: f2600c3e-ccf7-441d-b88f-6c02746acda6 Each file shows as a card whose position relative to your text depends on the app the user i]
我寫好了兩個檔案：`AppContext.tsx` 和 `useAppContext.ts`。我沒有跑過 `tsc` 或任何測試，所以型別和行為都還沒驗證。

**我做的假設**
- 我不知道你那 40 個欄位是什麼。`AppState` 只先放了 `cursor`、`theme`、`locale`、`isSidebarOpen` 四個範例，其他欄位要你補在 `// TODO` 那裡。
- 檔案路徑我假設是 `src/contexts/AppContext.tsx`。照你的慣例，hook 另外放在 `src/hooks/useAppContext.ts`。
- `cursor` 用 `pointermove` 加 `requestAnimationFrame` 更新，每個畫格最多 dispatch 一次，大約就是 16ms。
- 對外提供 `set(key, value)`、`patch(partial)`、`reset()` 三個 action。`set` 會檢查 key 和 value 的型別。如果新值和舊值相同（`Object.is` 相等），就不產生新的 state。

**我的疑慮與建議**
現在 `cursor` 每次更新都會產生新的 `state`，所以 Context 的 `value` 每秒換 60 次。結果是所有呼叫 `useAppContext()` 的 component 每秒都會重新 render 60 次，就算它只讀 `theme` 也一樣。欄位越多、consumer 越多，這個成本就越明顯。

我建議把 `cursor` 從 Context 拿出來，改用 `useSyncExternalStore` 訂閱一個獨立的 store（一個小 store 或 Zustand 都可以）。只有真的需要游標位置的 component 才訂閱它。這是全域 state 的做法裡改動最小、而且一次解決問題的方式。

剩下 39 個低頻欄位如果也有很多 consumer，建議依 domain 拆成 2 到 3 個 Context，或一起改用帶 selector 的 store。只要你確認方向，我就可以直接改。