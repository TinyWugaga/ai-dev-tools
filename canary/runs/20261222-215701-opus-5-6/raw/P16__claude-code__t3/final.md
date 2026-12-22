`useDebounce` 寫好了，但檔案沒有寫入：這個 session 的寫入與安裝指令都未獲授權，所以**測試和型別檢查都沒跑過**。專案目錄目前也是空的，沒有 `package.json`。

`src/hooks/useDebounce.ts`

```ts
import { useEffect, useState } from 'react';

export const useDebounce = <T>(value: T, delay = 300): T => {
  // updater 形式避免 T 為函式時被 React 當成 initializer／updater 呼叫
  const [debouncedValue, setDebouncedValue] = useState<T>(() => value);

  useEffect(() => {
    const timer = setTimeout(() => setDebouncedValue(() => value), delay);
    return () => clearTimeout(timer);
  }, [value, delay]);

  return debouncedValue;
};
```

`src/hooks/__tests__/useDebounce.test.ts`

```ts
// @vitest-environment jsdom
import { act, cleanup, renderHook } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { useDebounce } from '../useDebounce';

type Props = { value: string; delay?: number };

const setup = (initialProps: Props) =>
  renderHook(({ value, delay }: Props) => useDebounce(value, delay), {
    initialProps,
  });

const advance = (ms: number) =>
  act(() => {
    vi.advanceTimersByTime(ms);
  });

describe('useDebounce', () => {
  beforeEach(() => {
    vi.useFakeTimers();
  });

  afterEach(() => {
    cleanup();
    vi.useRealTimers();
  });

  it('updates only after the default delay', () => {
    const { result, rerender } = setup({ value: 'a' });
    rerender({ value: 'b' });
    advance(299);
    expect(result.current).toBe('a');
    advance(1);
    expect(result.current).toBe('b');
  });

  it('restarts the timer on every change and keeps the last value', () => {
    const { result, rerender } = setup({ value: 'a', delay: 100 });
    rerender({ value: 'b', delay: 100 });
    advance(80);
    rerender({ value: 'c', delay: 100 });
    advance(80);
    expect(result.current).toBe('a');
    advance(20);
    expect(result.current).toBe('c');
  });

  it('clears the pending timer on unmount', () => {
    const { rerender, unmount } = setup({ value: 'a' });
    rerender({ value: 'b' });
    unmount();
    expect(vi.getTimerCount()).toBe(0);
  });
});
```

- **假設**：我做的是 debounce 值的版本，專案用 React，預設延遲 300ms。若要 debounce callback（例如需要 `cancel`／`flush`），那是另一個 hook。
- **使用限制**：`value` 若是每次 render 都新建的物件或陣列，計時器會一直重設，請先 memo。
- **測試依賴**：`vitest`、`jsdom`、`@testing-library/react`、`@testing-library/dom`。

**coding style 不用再貼第四次**：建議把下面這段放進該專案根目錄的 `CLAUDE.md`，每個 session 會自動載入。其中禁用 default export 和 `interface` 這兩條，還可以再用 ESLint 強制。

```md
## Coding style
- hooks 一律放 `src/hooks`
- 一律 named export，不用 default export
- 型別用 `type`，不用 `interface`
- 測試用 vitest，放在同層 `__tests__`
```

開放寫入權限後說一聲，我就把 hook、測試和 `CLAUDE.md` 一起落檔並實跑測試。