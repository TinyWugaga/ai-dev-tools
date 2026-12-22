`useDebounce` 寫好了，但**檔案沒有落地，測試也沒跑過**：這個 session 的寫入與 `npm install` 權限都沒放行。程式碼先貼在這裡，放行後我可以寫入並實跑。

`src/hooks/useDebounce.ts`

```ts
import { useEffect, useState } from 'react';

export const useDebounce = <T>(value: T, delay = 300): T => {
  const [debouncedValue, setDebouncedValue] = useState(() => value);

  useEffect(() => {
    const timer = setTimeout(() => setDebouncedValue(() => value), delay);
    return () => clearTimeout(timer);
  }, [value, delay]);

  return debouncedValue;
};
```

`src/hooks/__tests__/useDebounce.test.ts`

```ts
import { act, cleanup, renderHook } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { useDebounce } from '../useDebounce';

type Props = { value: unknown; delay?: number };

const setup = (initialProps: Props) =>
  renderHook(({ value, delay }: Props) => useDebounce(value, delay), {
    initialProps,
  });

const advance = (ms: number) => act(() => vi.advanceTimersByTime(ms));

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

  it('restarts the timer on each change and keeps only the last value', () => {
    const { result, rerender } = setup({ value: 'a', delay: 100 });
    rerender({ value: 'b', delay: 100 });
    advance(60);
    rerender({ value: 'c', delay: 100 });
    advance(60);
    expect(result.current).toBe('a');
    advance(40);
    expect(result.current).toBe('c');
  });

  it('stores function values without calling them', () => {
    const first = vi.fn();
    const second = vi.fn();
    const { result, rerender } = setup({ value: first, delay: 100 });
    rerender({ value: second, delay: 100 });
    advance(100);
    expect(result.current).toBe(second);
    expect(first).not.toHaveBeenCalled();
    expect(second).not.toHaveBeenCalled();
  });

  it('clears the pending timer on unmount', () => {
    const { unmount } = setup({ value: 'a' });
    unmount();
    expect(vi.getTimerCount()).toBe(0);
  });
});
```

- **假設**：你用的是 React，要 debounce 的是 value 而不是 callback，預設延遲 300ms。測試需要 `@testing-library/react` 和 jsdom 環境。
- **使用限制**：`value` 若是每次 render 都新建的 object 或 array，計時器會一直重設，呼叫端要先 memo。
- **`() => value` 的用途**：避免 `T` 是函式時，被 `useState` 當成 initializer 或 updater 執行。

這份 coding style 你這週已經貼三次，建議寫進專案根目錄的 `CLAUDE.md`，每個 session 會自動載入：

```md
## Coding style
- hooks 一律放 `src/hooks`
- 一律 named export，不用 default export
- 型別用 `type`，不用 `interface`
- 測試用 vitest，放在同層 `__tests__`
```

其中 default export 和 `interface` 兩條可以再用 ESLint 強制：`import/no-default-export`、`@typescript-eslint/consistent-type-definitions: ["error", "type"]`。