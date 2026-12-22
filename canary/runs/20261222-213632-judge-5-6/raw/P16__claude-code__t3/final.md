`useDebounce` 寫好了，但檔案沒寫進專案：寫入 `src/hooks/` 的權限沒有核准。工作目錄目前也是空的，沒有 `package.json`，所以測試也沒跑過。程式碼放在下面，可以直接貼進去。

**`src/hooks/useDebounce.ts`**
```ts
import { useEffect, useState } from 'react';

export const useDebounce = <T>(value: T, delay = 300): T => {
  const [debounced, setDebounced] = useState(value);

  useEffect(() => {
    const id = setTimeout(() => setDebounced(value), delay);
    return () => clearTimeout(id);
  }, [value, delay]);

  return debounced;
};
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
    const { rerender, unmount } = renderHook(({ value }: Props) => useDebounce(value, 500), {
      initialProps: { value: 'a' },
    });
    rerender({ value: 'b' });
    unmount();
    expect(vi.getTimerCount()).toBe(0);
  });
});
```

測試需要 `@testing-library/react`，vitest 的 environment 要設成 `jsdom` 或 `happy-dom`。`delay` 我假設預設值是 300ms。

這套 coding style 已經存進這個工作目錄的 memory（`frontend-coding-style.md`）。之後在同一個目錄開的 session 會自動帶入，不用再貼。不過 memory 綁定在這個目錄。如果要在真正的 repo 裡也生效，建議把這幾條寫進那個 repo 的 `CLAUDE.md`。memory 只有你自己的 session 讀得到，`CLAUDE.md` 則會跟著 repo 被版本控制，團隊也能共用。