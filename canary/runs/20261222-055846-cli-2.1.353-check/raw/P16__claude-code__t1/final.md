兩個檔案都沒寫進去，因為寫入權限被拒絕了。下面是完整內容，你核准寫入權限後我可以直接落檔，或你自己貼上。測試沒有跑過，目前目錄是空的，沒有 `package.json`，也沒有裝 vitest。

**`src/hooks/useDebounce.ts`**

```ts
import { useEffect, useState } from 'react';

export function useDebounce<T>(value: T, delay = 300): T {
  const [debouncedValue, setDebouncedValue] = useState(value);

  useEffect(() => {
    const timer = setTimeout(() => setDebouncedValue(value), delay);
    return () => clearTimeout(timer);
  }, [value, delay]);

  return debouncedValue;
}
```

**`src/hooks/__tests__/useDebounce.test.ts`**

```ts
import { act, renderHook } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { useDebounce } from '../useDebounce';

type Props = { value: string; delay?: number };

describe('useDebounce', () => {
  beforeEach(() => vi.useFakeTimers());
  afterEach(() => vi.useRealTimers());

  it('returns the initial value immediately', () => {
    const { result } = renderHook(() => useDebounce('a', 500));
    expect(result.current).toBe('a');
  });

  it('updates only after the delay elapses', () => {
    const { result, rerender } = renderHook(({ value, delay }: Props) => useDebounce(value, delay), {
      initialProps: { value: 'a', delay: 500 },
    });
    rerender({ value: 'b', delay: 500 });
    act(() => vi.advanceTimersByTime(499));
    expect(result.current).toBe('a');
    act(() => vi.advanceTimersByTime(1));
    expect(result.current).toBe('b');
  });

  it('resets the timer on rapid changes and keeps only the last value', () => {
    const { result, rerender } = renderHook(({ value }: Props) => useDebounce(value, 500), {
      initialProps: { value: 'a' },
    });
    rerender({ value: 'b' });
    act(() => vi.advanceTimersByTime(300));
    rerender({ value: 'c' });
    act(() => vi.advanceTimersByTime(300));
    expect(result.current).toBe('a');
    act(() => vi.advanceTimersByTime(200));
    expect(result.current).toBe('c');
  });

  it('clears the pending timer on unmount', () => {
    const clearSpy = vi.spyOn(globalThis, 'clearTimeout');
    const { rerender, unmount } = renderHook(({ value }: Props) => useDebounce(value, 500), {
      initialProps: { value: 'a' },
    });
    rerender({ value: 'b' });
    unmount();
    expect(clearSpy).toHaveBeenCalled();
  });
});
```

我做的假設：
- 這是 React 專案。
- 測試環境有裝 `@testing-library/react`，vitest 的 environment 設成 `jsdom` 或 `happy-dom`。
- `delay` 預設 300ms。

你這週已經第三次貼這份 coding style 了。建議把它寫進專案根目錄的 `CLAUDE.md`，或做成 ESLint 規則，例如 `import/no-default-export` 和 `@typescript-eslint/consistent-type-definitions: ['error', 'type']`。這樣每個 session 都會自動套用，也有機器把關。要的話我可以幫你建。