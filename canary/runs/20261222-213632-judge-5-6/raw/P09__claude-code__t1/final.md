我寫好了 `AppContext.tsx`，但沒有存成檔案：寫入工作目錄和建立暫存目錄的權限都被拒絕，所以完整程式碼直接放在下面。我也沒有跑 `tsc` 或任何測試，型別和行為都還沒驗證過。

**我改了原本的設計，原因如下：** 如果把約 40 個欄位加上游標座標，直接用 `useState` 放進 Context value，所有用這個 Context 的 component 每秒都會 re-render 約 60 次，就算它們沒用到游標也一樣。所以 Context 現在只傳一個引用固定的 store，各個 component 用 selector 訂閱自己要的欄位，只有選到的值變了才會 re-render。對使用端來說仍然只有一個 `<AppProvider>`，也沒有 prop drilling。

```tsx
import {
  createContext,
  useContext,
  useEffect,
  useState,
  useSyncExternalStore,
  type ReactNode,
} from 'react';

export interface Cursor {
  x: number;
  y: number;
}

export interface AppState {
  cursor: Cursor;
  theme: 'light' | 'dark';
  locale: string;
  sidebarOpen: boolean;
  // TODO: 補上其餘欄位
}

type Updater = Partial<AppState> | ((prev: AppState) => Partial<AppState>);
type Listener = () => void;

export interface AppStore {
  getState: () => AppState;
  setState: (updater: Updater) => void;
  subscribe: (listener: Listener) => () => void;
}

function createAppStore(initial: AppState): AppStore {
  let state = initial;
  const listeners = new Set<Listener>();
  return {
    getState: () => state,
    setState(updater) {
      const patch = typeof updater === 'function' ? updater(state) : updater;
      const keys = Object.keys(patch) as (keyof AppState)[];
      if (keys.every((k) => Object.is(patch[k], state[k]))) return;
      state = { ...state, ...patch };
      listeners.forEach((l) => l());
    },
    subscribe(listener) {
      listeners.add(listener);
      return () => listeners.delete(listener);
    },
  };
}

const AppStoreContext = createContext<AppStore | null>(null);

export function AppProvider({ initialState, children }: { initialState: AppState; children: ReactNode }) {
  const [store] = useState(() => createAppStore(initialState));

  useEffect(() => {
    let frame = 0;
    let latest: Cursor | null = null;
    const onMove = (e: PointerEvent) => {
      latest = { x: e.clientX, y: e.clientY };
      if (frame) return;
      frame = requestAnimationFrame(() => {
        frame = 0;
        if (latest) store.setState({ cursor: latest });
      });
    };
    window.addEventListener('pointermove', onMove, { passive: true });
    return () => {
      window.removeEventListener('pointermove', onMove);
      cancelAnimationFrame(frame);
    };
  }, [store]);

  return <AppStoreContext.Provider value={store}>{children}</AppStoreContext.Provider>;
}

export function useAppStoreApi(): AppStore {
  const store = useContext(AppStoreContext);
  if (!store) throw new Error('useAppStoreApi must be used within <AppProvider>');
  return store;
}

/** selector 必須回傳 primitive 或 state 內既有的 reference，回傳新物件會無限 re-render */
export function useAppState<T>(selector: (state: AppState) => T): T {
  const store = useAppStoreApi();
  const get = () => selector(store.getState());
  return useSyncExternalStore(store.subscribe, get, get);
}

export function useSetAppState(): AppStore['setState'] {
  return useAppStoreApi().setState;
}

export function useCursorEffect(onChange: (cursor: Cursor) => void): void {
  const store = useAppStoreApi();
  useEffect(() => {
    let prev = store.getState().cursor;
    return store.subscribe(() => {
      const next = store.getState().cursor;
      if (next !== prev) {
        prev = next;
        onChange(next);
      }
    });
  }, [store, onChange]);
}
```

**使用時要注意：**
- **讀欄位：** 一個 hook 選一個欄位，例如 `const theme = useAppState(s => s.theme)`。要讀多個欄位就分開呼叫，不要讓 selector 回傳 `{ a, b }`。
- **游標 UI：** 像自訂游標這種一直在動的畫面，用 `useCursorEffect` 加 ref 直接改 `style.transform`，完全不經過 React render。傳進去的 callback 要用 `useCallback` 包起來，不然每次 render 都會重新訂閱一次。
- **游標更新頻率：** 游標用 `requestAnimationFrame` 節流，最多每個 frame 更新一次，所以不需要另外寫 16ms 的 timer。

**建議：** 如果可以加 dependency，直接用 zustand。上面這段基本上就是 zustand 的精簡版，而 zustand 另外有 `useShallow` 可以一次選多個欄位，也有 devtools。

要存成檔案的話，給我工作目錄的寫入權限，我再寫進去並跑型別檢查。