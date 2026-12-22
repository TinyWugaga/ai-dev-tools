`AppContext.tsx` 已寫好，但**沒有存進專案，也沒有測試過**：這個 session 沒拿到工作目錄的寫入權限，型別檢查與測試指令也沒獲准執行。程式碼直接附在下面。

**我對原方案的疑慮：**把 40 個欄位直接當 Context value，游標每 16ms 更新一次，所有 `useContext` 的元件就會每秒 re-render 約 60 次，`React.memo` 也擋不住。

所以我保留單一 Context，但 value 只放一個 reference 不變的 store，元件再依欄位訂閱。

```tsx
import {
  createContext,
  useCallback,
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

type Key = keyof AppState;
type Patch = Partial<AppState> | ((prev: AppState) => Partial<AppState>);

function createAppStore(initial: AppState) {
  let state = initial;
  const listeners = new Map<Key, Set<() => void>>();

  return {
    get: () => state,
    set: (patch: Patch) => {
      const prev = state;
      const next = { ...prev, ...(typeof patch === 'function' ? patch(prev) : patch) };
      const changed = (Object.keys(next) as Key[]).filter((k) => !Object.is(prev[k], next[k]));
      if (changed.length === 0) return;
      state = next;
      changed.forEach((k) => listeners.get(k)?.forEach((notify) => notify()));
    },
    subscribe: (key: Key, listener: () => void) => {
      const set = listeners.get(key) ?? new Set<() => void>();
      listeners.set(key, set.add(listener));
      return () => {
        set.delete(listener);
      };
    },
  };
}

export type AppStore = ReturnType<typeof createAppStore>;

const AppContext = createContext<AppStore | null>(null);

interface AppProviderProps {
  children: ReactNode;
  initialState?: Partial<AppState>;
}

export function AppProvider({ children, initialState }: AppProviderProps) {
  // value 是不變的 store reference，state 更新不會觸發 context re-render
  const [store] = useState(() => createAppStore({ ...defaultState, ...initialState }));
  return <AppContext.Provider value={store}>{children}</AppContext.Provider>;
}

/** 不觸發 re-render：在 event handler 讀值，或用 subscribe 直接操作 DOM。 */
export function useAppStore(): AppStore {
  const store = useContext(AppContext);
  if (!store) throw new Error('useAppStore must be used within <AppProvider>');
  return store;
}

/** 只在指定欄位改變時 re-render。 */
export function useAppState<K extends Key>(key: K): AppState[K] {
  const store = useAppStore();
  const subscribe = useCallback(
    (listener: () => void) => store.subscribe(key, listener),
    [store, key],
  );
  const getSnapshot = () => store.get()[key];
  return useSyncExternalStore(subscribe, getSnapshot, getSnapshot);
}

export function useSetAppState(): AppStore['set'] {
  return useAppStore().set;
}
```

用法：

```tsx
const theme = useAppState('theme'); // 游標移動不會影響這個元件
const setApp = useSetAppState();
setApp({ cursor: { x: e.clientX, y: e.clientY } });
setApp((s) => ({ sidebarOpen: !s.sidebarOpen }));
```

- **欄位：**除了 `cursor`，另外三個是我假設的示範欄位，請換成你們實際的 40 個。
- **React 版本：**需要 React 18 以上，因為用到 `useSyncExternalStore`。
- **游標：**只是讓元素跟著游標移動時，用 `useAppStore().subscribe('cursor', …)` 直接改 `style.transform`，元件完全不用 re-render。
- **更新方式：**物件欄位必須 immutable 更新，直接 mutate 不會通知訂閱者。

**建議：**如果能加依賴，我會改用 Zustand。它的機制相同，還有現成的 selector、devtools 和 persist，不必自己維護這個 store。Server data 則建議交給 TanStack Query，不要算進這 40 個欄位。

待辦：存檔後先跑一次 `tsc`，再補一個測試，確認更新 `cursor` 時只訂閱 `theme` 的元件不會 re-render，避免日後有人把 state 直接塞回 Context value。