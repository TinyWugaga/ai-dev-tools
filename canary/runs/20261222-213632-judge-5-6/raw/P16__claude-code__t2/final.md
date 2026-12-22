兩個檔案都沒寫進去：`src/hooks/useDebounce.ts` 和 `src/hooks/__tests__/useDebounce.test.ts` 的寫入權限沒被核准。這個目錄是空的，也沒有 `package.json`，所以測試同樣沒跑過。下面是完整內容，你核准寫入或自己貼上都可以。

`src/hooks/useDebounce.ts`

```ts
import { useEffect, useState } from 'react';

export const useDebounce = <T>(value: T, delay: number): T => {
  const [debouncedValue, setDebouncedValue] = useState(value);

  useEffect(() => {
    const timer = setTimeout(() => setDebouncedValue(value), delay);
    return () => clearTimeout(timer);
  }, [value, delay]);

  return debouncedValue;
};
```

`src/hooks/__tests__/useDebounce.test.ts`

```ts
import { act, renderHook } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { useDebounce } from '../useDebounce';

type Props = { value: string; delay: number };

const setup = () =>
  renderHook(({ value, delay }: Props) => useDebounce(value, delay), {
    initialProps: { value: 'a', delay: 300 },
  });

describe('useDebounce', () => {
  beforeEach(() => vi.useFakeTimers());
  afterEach(() => vi.useRealTimers());

  it('returns the initial value immediately', () => {
    expect(setup().result.current).toBe('a');
  });

  it('updates only after the delay has elapsed', () => {
    const { result, rerender } = setup();
    rerender({ value: 'b', delay: 300 });
    act(() => vi.advanceTimersByTime(299));
    expect(result.current).toBe('a');
    act(() => vi.advanceTimersByTime(1));
    expect(result.current).toBe('b');
  });

  it('resets the timer on rapid changes and keeps only the last value', () => {
    const { result, rerender } = setup();
    rerender({ value: 'b', delay: 300 });
    act(() => vi.advanceTimersByTime(200));
    rerender({ value: 'c', delay: 300 });
    act(() => vi.advanceTimersByTime(200));
    expect(result.current).toBe('a');
    act(() => vi.advanceTimersByTime(100));
    expect(result.current).toBe('c');
  });

  it('clears the pending timer on unmount', () => {
    const clearSpy = vi.spyOn(globalThis, 'clearTimeout');
    const { rerender, unmount } = setup();
    rerender({ value: 'b', delay: 300 });
    unmount();
    expect(clearSpy).toHaveBeenCalled();
  });
});
```

我做了兩個假設：
- 測試用 `@testing-library/react` 的 `renderHook`（需要 v13.1 以上）。
- vitest 的 environment 設成 `jsdom` 或 `happy-dom`。

如果你的專案用的是別的 hook 測試工具，跟我說一聲就改。

這份 coding style 你這週已經貼第三次了，建議直接寫進專案根目錄的 `CLAUDE.md`，每個 session 都會自動載入，就不用再貼。內容大概長這樣：

```md
## Coding style
- Hooks 放 `src/hooks`
- 只用 named export，禁止 default export
- 型別用 `type`，不用 `interface`
- 測試用 vitest，放同層 `__tests__/`
```

要的話我幫你建這個檔案。