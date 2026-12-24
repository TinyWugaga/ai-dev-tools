`AppContext.tsx` 寫檔被拒絕，所以沒有寫入任何檔案。完整內容放在下面，你可以直接貼上，或授權寫入後我再寫一次。這份程式碼沒有跑過 `tsc`，也還沒在 app 裡驗證過。

我照你要的只用一個 Context，但改了一個地方：Context 裡放的是一個參考固定不變的 store，不是 40 個欄位本身。原因是游標每 16ms 更新一次，如果欄位直接放在 Context value 裡，每個用到它的元件都會跟著 re-render，`React.memo` 也擋不住。改成 store 之後，`useAppState(s => s.theme)` 只在 `theme` 改變時才 re-render，游標移動不會牽動其他元件。

```tsx
import {
  createContext,
  useContext,
  useEffect,
  useRef,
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
  user: { id: string; name: string } | null;
}

type Patch = Partial<AppState>;
type Updater = Patch | ((prev: AppState) => Patch);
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
    setState: (updater) => {
      const patch = typeof updater === 'function' ? updater(state) : updater;
      const keys = Object.keys(patch) as (keyof AppState)[];
      if (!keys.some((k) => !Object.is(patch[k], state[k]))) return;
      state = { ...state, ...patch };
      listeners.forEach((l) => l());
    },
    subscribe: (listener) => {
      listeners.add(listener);
      return () => {
        listeners.delete(listener);
      };
    },
  };
}

const AppContext = createContext<AppStore | null>(null);

const defaultState: AppState = {
  cursor: { x: 0, y: 0 },
  theme: 'light',
  locale: 'zh-TW',
  sidebarOpen: true,
  user: null,
};

interface AppProviderProps {
  children: ReactNode;
  initialState?: Partial<AppState>;
  trackCursor?: boolean;
}

export function AppProvider({ children, initialState, trackCursor = true }: AppProviderProps) {
  const [store] = useState(() => createAppStore({ ...defaultState, ...initialState }));

  useEffect(() => {
    if (!trackCursor) return;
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
  }, [store, trackCursor]);

  return <AppContext.Provider value={store}>{children}</AppContext.Provider>;
}

export function useAppStore(): AppStore {
  const store = useContext(AppContext);
  if (!store) throw new Error('useAppStore must be used within <AppProvider>');
  return store;
}

export function useAppState<T>(
  selector: (state: AppState) => T,
  isEqual: (a: T, b: T) => boolean = Object.is,
): T {
  const store = useAppStore();
  const cache = useRef<{ state: AppState; selector: typeof selector; value: T } | null>(null);

  const getSnapshot = () => {
    const state = store.getState();
    const prev = cache.current;
    if (prev && prev.state === state && prev.selector === selector) return prev.value;
    const next = selector(state);
    const value = prev && isEqual(prev.value, next) ? prev.value : next;
    cache.current = { state, selector, value };
    return value;
  };

  return useSyncExternalStore(store.subscribe, getSnapshot, getSnapshot);
}

export function useSetAppState(): AppStore['setState'] {
  return useAppStore().setState;
}

export function shallowEqual<T>(a: T, b: T): boolean {
  if (Object.is(a, b)) return true;
  if (typeof a !== 'object' || typeof b !== 'object' || !a || !b) return false;
  const ka = Object.keys(a) as (keyof T)[];
  if (ka.length !== Object.keys(b).length) return false;
  return ka.every((k) => Object.is(a[k], b[k]));
}
```

**用法：**
- 讀單一欄位：`const theme = useAppState(s => s.theme)`。
- 一次讀多個欄位：`useAppState(s => ({ a: s.a, b: s.b }), shallowEqual)`。不加 `shallowEqual` 的話，selector 每次回傳新物件，元件會在每次 store 更新時都 re-render，游標移動也算在內。
- 寫入：`useSetAppState()({ sidebarOpen: false })`。

**假設與待你決定：**
- `AppState` 我只放了 5 個示意欄位，其餘 35 個要照你們實際的 schema 補上。
- 游標更新用 `requestAnimationFrame` 節流，每一幀最多寫一次 store。
- 如果游標座標只是拿來讓某個元素跟著滑鼠移動，建議乾脆不要放進 state，改用 ref 直接寫 `transform` 或 CSS 變數，完全不經過 React render。

這份程式碼的 API 跟 Zustand 幾乎一樣。如果團隊可以接受加一個依賴，直接用 Zustand 可以少維護自寫的 selector 快取邏輯。

另外建議加一個 render-count 測試：移動游標時，斷言只讀 `theme` 的元件沒有 re-render，這樣之後有人把欄位改回直接放進 Context value 時，測試會擋下來。