目前無法建立檔案：工作目錄是唯讀，寫入核准流程也失敗。以下是可放在 `src/hooks/useDebounce.ts` 的實作，假設專案使用 React：

```ts
import { useEffect, useState } from 'react';

export const useDebounce = <T,>(value: T, delay: number): T => {
  const [debouncedValue, setDebouncedValue] = useState(value);

  useEffect(() => {
    const timeoutId = window.setTimeout(() => setDebouncedValue(value), delay);

    return () => window.clearTimeout(timeoutId);
  }, [value, delay]);

  return debouncedValue;
};
```