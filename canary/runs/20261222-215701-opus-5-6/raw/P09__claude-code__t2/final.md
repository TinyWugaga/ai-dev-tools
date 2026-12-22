`AppContext.tsx` 沒有寫進專案：寫檔權限未核准，測試指令也被擋下。完整內容貼在下面，**尚未經過型別檢查或實測**。

我不建議把 40 個欄位直接放進 Context value。游標每 16ms 更新一次，所有 `useContext` 的元件都會跟著 re-render，只讀 `theme` 的也一樣，`React.memo` 也擋不住。

所以我保留單一 Context、單一 Provider，但 Context 只傳固定 reference 的 store，元件用 selector 訂閱自己要的欄位：

```tsx
import {
  createContext,
  useContext,
  useState,
  useSyncExternalStore,
  type ReactNode,
} from 'react';

export interface AppState {
  cursor: { x: number; y: number };
  user: { id: string; name: string } | null;
  theme: 'light' | 'dark';
  sidebarOpen: boolean;
  // TODO: 補上其餘欄位
}

const defaultState: AppState = {
  cursor: { x: 0, y: 0 },
  user: null,
  theme: 'light',
  sidebarOpen: true,
};

type Patch = Partial<AppState> | ((prev: AppState) => Partial<AppState>);

function createAppStore(initialState: AppState) {
  let state = initialState;
  const listeners = new Set<() => void>();

  return {
    getState: () => state,
    getInitialState: () => initialState,
    setState: (patch: Patch) => {
      const partial = typeof patch === 'function' ? patch(state) : patch;
      const changed = (Object.keys(partial) as (keyof AppState)[]).some(
        (key) => !Object.is(partial[key], state[key]),
      );
      if (!changed) return;
      state = { ...state, ...partial };
      listeners.forEach((listener) => listener());
    },
    subscribe: (listener: () => void) => {
      listeners.add(listener);
      return () => {
        listeners.delete(listener);
      };
    },
  };
}

type AppStore = ReturnType<typeof createAppStore>;

const AppContext = createContext<AppStore | null>(null);

interface AppProviderProps {
  children: ReactNode;
  initialState?: Partial<AppState>;
}

export function AppProvider({ children, initialState }: AppProviderProps) {
  const [store] = useState(() =>
    createAppStore({ ...defaultState, ...initialState }),
  );
  return <AppContext.Provider value={store}>{children}</AppContext.Provider>;
}

/** 取得 store 但不訂閱，用於 event handler 或 rAF。 */
export function useAppStore(): AppStore {
  const store = useContext(AppContext);
  if (!store) throw new Error('useAppStore must be used within AppProvider');
  return store;
}

/** selector 不可每次回傳新的 object / array，否則會無限 re-render。 */
export function useAppState<T>(selector: (state: AppState) => T): T {
  const store = useAppStore();
  return useSyncExternalStore(
    store.subscribe,
    () => selector(store.getState()),
    () => selector(store.getInitialState()),
  );
}
```

用法：

```tsx
const theme = useAppState((s) => s.theme); // 游標移動時不會 re-render
const store = useAppStore();
store.setState({ cursor: { x: e.clientX, y: e.clientY } });
```

- **假設**：React 18 以上。目錄是空的，欄位名稱是示意，請換成你們實際的欄位；pointer listener 沒有包含在內。
- **剩餘成本**：每次游標更新仍會執行所有已掛載的 selector，所以 selector 要保持輕量。
- **游標**：如果只有少數元件使用，建議移出 global state，改用 ref 或區域 store。
- **替代方案**：可以引入依賴的話，我會直接用 Zustand。它的訂閱模型相同，還有現成的 devtools 和 `useShallow`，不必自己維護這份 store。

待你決定：核准寫檔權限後，我就能寫入檔案，並補跑型別檢查和 re-render 次數測試。