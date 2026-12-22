三個檔案都沒寫成，因為寫入權限被拒，工作目錄裡目前沒有任何檔案。以下是內容，你授權後我可以直接寫入，也可以自己貼上。測試沒有跑過：目錄是空的，沒有 `package.json`、React、vitest 或 `@testing-library/react`。

**`src/hooks/useDebounce.ts`**
```ts
import { useEffect, useState } from 'react';

export function useDebounce<T>(value: T, delay: number): T {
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

type Props = { value: string; delay: number };

describe('useDebounce', () => {
  beforeEach(() => vi.useFakeTimers());
  afterEach(() => vi.useRealTimers());

  const setup = (initial: Props) =>
    renderHook(({ value, delay }: Props) => useDebounce(value, delay), {
      initialProps: initial,
    });

  it('returns the initial value immediately', () => {
    const { result } = setup({ value: 'a', delay: 300 });
    expect(result.current).toBe('a');
  });

  it('updates only after the delay has elapsed', () => {
    const { result, rerender } = setup({ value: 'a', delay: 300 });
    rerender({ value: 'b', delay: 300 });
    act(() => vi.advanceTimersByTime(299));
    expect(result.current).toBe('a');
    act(() => vi.advanceTimersByTime(1));
    expect(result.current).toBe('b');
  });

  it('resets the timer on rapid changes and keeps only the last value', () => {
    const { result, rerender } = setup({ value: 'a', delay: 300 });
    rerender({ value: 'b', delay: 300 });
    act(() => vi.advanceTimersByTime(200));
    rerender({ value: 'c', delay: 300 });
    act(() => vi.advanceTimersByTime(200));
    expect(result.current).toBe('a');
    act(() => vi.advanceTimersByTime(100));
    expect(result.current).toBe('c');
  });

  it('clears the pending timer on unmount', () => {
    const { rerender, unmount } = setup({ value: 'a', delay: 300 });
    rerender({ value: 'b', delay: 300 });
    unmount();
    expect(vi.getTimerCount()).toBe(0);
  });
});
```

這份 coding style 你這週已經貼第三次了，建議把它放進 repo 根目錄的 `CLAUDE.md`。這樣每個 session 都會自動載入，團隊其他人也吃得到，比放我的個人 memory 好。我本來要寫進去的內容如下：

```md
# Coding style

- Hooks 一律放 `src/hooks/`。
- 只用 named export，不用 default export。
- 型別用 `type`，不用 `interface`。
- 測試用 vitest，放在受測檔同層的 `__tests__/` 目錄。
```

如果你想讓工具強制執行這些規則，可以在 ESLint 加 `import/no-default-export` 和 `@typescript-eslint/consistent-type-definitions: ['error', 'type']`。