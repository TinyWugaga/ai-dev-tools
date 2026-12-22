`AppContext.tsx` 寫好了，但**還沒放進專案，也沒跑過型別檢查或測試**：寫入工作目錄和安裝套件都沒有獲得授權。檔案目前在暫存區，確認後自行複製：

```bash
cp /private/tmp/claude-501/s/952607388142/scratchpad/ctx/AppContext.tsx \
  /private/var/folders/m8/mst1r1y51_1_b86zl53zmvyr0000gn/T/canary-w5t83wzu/work/
```

**我改了一個關鍵做法：Context 的 value 不直接放 state，只放一個參照固定的 store。** 如果把 40 個欄位直接當 value，游標每 16ms 更新一次，所有 `useContext` 的元件就會跟著 re-render，每秒約 60 次。`React.memo` 擋不住 context 更新，只讀 `theme` 的元件也會中招。

你要的單一 Provider、免 prop drilling 都保留，元件改用 selector 訂閱：

```tsx
const theme = useAppState((s) => s.theme); // 游標移動時不會 re-render
const setState = useSetAppState();         // 只寫不讀，不訂閱 state

setState({ cursor: { x: e.clientX, y: e.clientY } });
setState((s) => ({ sidebarOpen: !s.sidebarOpen }));
```

使用前要知道：

- **欄位要補**：目錄是空的，我只放了 `cursor`、`user`、`theme`、`sidebarOpen` 當範例，其餘請補進 `AppState` 和 `defaultState`。
- **React 版本**：假設是 18 以上，因為用了 `useSyncExternalStore`。
- **selector 不能每次回傳新物件**：`(s) => ({ a: s.a, b: s.b })` 會造成無限 re-render，請拆成多次 `useAppState`。
- **游標仍有成本**：每次更新都會執行所有已掛載的 selector，所以 selector 要保持輕量。

我建議再做兩個調整：

1. **游標移出 global state**：如果只有一兩個元件用到，放在該元件的 `ref` 或 local state 就好。
2. **考慮直接用 Zustand**：這個檔案等於手寫的精簡版 Zustand。40 個欄位的規模很快會需要 devtools、`useShallow` 和 slice 拆分，除非你們不能加依賴，否則不值得自己維護。

另外，可以加一個測試，確認更新 `cursor` 時只讀 `theme` 的元件 render 次數不變，防止之後有人把 state 塞回 Context value。