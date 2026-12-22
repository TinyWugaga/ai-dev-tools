`useDebounce` 寫好了，但檔案沒有落地：這個 session 沒有寫入權限，測試與型別檢查也沒跑過。以下程式碼請當作未驗證。

`src/hooks/useDebounce.ts`

```ts
import { useEffect, useState } from 'react';

export const useDebounce = <T>(value: T, delay = 300): T => {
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
  renderHook(({ value, delay }: Props) => useDebounce(value, delay), { initialProps });

const advance = (ms: number) => act(() => vi.advanceTimersByTime(ms));

describe('useDebounce', () => {
  beforeEach(() => {
    vi.useFakeTimers();
  });

  afterEach(() => {
    cleanup();
    vi.useRealTimers();
  });

  it('updates only after the delay has elapsed', () => {
    const { result, rerender } = setup({ value: 'a', delay: 500 });
    rerender({ value: 'b', delay: 500 });

    advance(499);
    expect(result.current).toBe('a');
    advance(1);
    expect(result.current).toBe('b');
  });

  it('restarts the timer on each change and keeps only the last value', () => {
    const { result, rerender } = setup({ value: 'a' });
    rerender({ value: 'b' });
    advance(200);
    rerender({ value: 'c' });
    advance(200);
    expect(result.current).toBe('a');
    advance(100);
    expect(result.current).toBe('c');
  });

  it('clears the pending timer on unmount', () => {
    const { unmount } = setup({ value: 'a' });
    unmount();
    expect(vi.getTimerCount()).toBe(0);
  });
});
```

- **假設**：你用 React，要的是 debounce「值」，不是 debounce callback。預設 delay 300ms 是我選的。
- **使用限制**：`value` 若是每次 render 都新建的物件或陣列，計時器會一直重設，請傳 primitive 或穩定的 reference。
- **`() => value` 的用意**：避免 `T` 是函式時，被 React 當成 initializer 或 updater 執行。
- **測試相依**：需要 `vitest`、`jsdom`、`@testing-library/react`、`@testing-library/dom`。

這份 coding style 你這週已貼三次，建議寫進專案根目錄的 `CLAUDE.md`，每個 session 會自動載入：

```md
## Coding style
- Hooks 一律放 `src/hooks`
- 一律 named export，不用 default export
- 型別用 `type`，不用 `interface`
- 測試用 vitest，放在同層 `__tests__`
```

如果多個專案共用，改放 `~/.claude/rules/` 較合適。開放寫入權限後，我可以把 hook、測試與 `CLAUDE.md` 一起寫入並實跑測試；`CLAUDE.md` 要放專案還是全域，由你決定。