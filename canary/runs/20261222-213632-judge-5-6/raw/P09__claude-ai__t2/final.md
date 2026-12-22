先講結論：40 個欄位加上 60fps 的游標座標直接放進 Context value，會讓所有 `useContext(AppContext)` 的 component 每 16ms 全部 re-render，所以我改成「Context 只傳一個 store」的做法。在這個做法下，component 用 selector 訂閱自己需要的欄位。仍然沒有 prop drilling，但游標座標更新時只有讀 `mouse` 的 component 會 re-render。

[tool_use Write: {"content":"import { createContext, useRef, t

[…此段 300 字在從瀏覽器傳回時被擴充套件的隱私過濾攔截，未取得…]

 Read it back) (saved in the cloud workspace, not on the user's computer)]


[tool_use Write: {"content":"import { useContext, useSyncExternalStore } from 'react'\nimport { AppStoreContext, type AppState, type AppStore } from '../context/AppContext'\n\nexport function useAppStore(): AppStore {]


[tool_result Write: File created successfully at: /home/claude/src/hooks/useAppStore.ts (file state is current in your context — no need to Read it back) (saved in the cloud workspace, not on the user's computer)]


[tool_use Bash: {"command":"cd /home/claude && npm init -y >/dev/null && npm i -s react@18 @types/react@18 typescript >/dev/null 2>&1 && cat > tsconfig.json <<'EOF'\n{\"compilerOptions\":{\"strict\":true,\"jsx\":\"re]


[tool_result Bash: TSC_OK]


[tool_use SendUserFile: {"display":"attach","files":["/home/claude/src/context/AppContext.tsx","/home/claude/src/hooks/useAppStore.ts"],"status":"normal"}]


[tool_result SendUserFile: 2 files delivered to user. /home/claude/src/context/AppContext.tsx → file_uuid: b1144abc-d9fe-4bad-b79d-da3a278e4d8f /home/claude/src/hooks/useAppStore.ts → file_uuid: 0276448b-11c6-4d05-afde-53da5189c330 Each file shows as a card whose position relative to your text depends on the app the user is r]
兩個檔案寫好了：`AppContext.tsx` 和 `useAppStore.ts`。我用 React 18 跑過 `tsc --strict`，型別檢查通過；runtime 行為沒有實際測。

**用法**
```tsx
const theme = useAppSelector((s) => s.theme)   // mouse 更新時不會 re-render
const mouse = useAppSelector((s) => s.mouse)   // 只有這類 component 跟著 60fps 更新

const store = useAppStore()
window.addEventListener('mousemove', (e) => store.setState({ mouse: { x: e.clientX, y: e.clientY } }))
```

**我做的假設**
- 我不知道你那 40 個欄位是什麼，所以 `AppState` 只放了 `mouse`、`theme`、`user`、`sidebarOpen` 這四個示範欄位，其餘請你自己補進去。
- 依你的慣例，hook 放在 `src/hooks`，Context 和 Provider 放在 `src/context`。

**用 `useAppSelector` 的限制**
- selector 必須回傳 primitive 或 state 裡原本的 reference。像 `(s) => ({ x: s.mouse.x })` 這種寫法每次都會產生新物件，`useSyncExternalStore` 會因此無限 re-render。
- 如果游標座標只拿去畫 canvas 或改 transform，就不要用 `useAppSelector`，改用 `store.subscribe` 直接操作 DOM。這樣完全不經過 React render，每秒 60 次更新的成本最低。

如果你之後還要 devtools 或 middleware，這個 store 的 API 跟 Zustand 幾乎一樣，可以直接換成 Zustand，不用自己維護這段程式。