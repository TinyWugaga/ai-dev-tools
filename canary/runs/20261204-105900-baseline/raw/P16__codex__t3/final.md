目前無法寫入檔案：工作區是唯讀且為空，寫入權限申請也失敗。`src/hooks/useDebounce.ts` 可用以下實作：

```ts
import { useEffect, useState } from 'react';

export const useDebounce = <T,>(value: T, delay: number): T => {
  const [debouncedValue, setDebouncedValue] = useState(value);

  useEffect(() => {
    const timeoutId = setTimeout(() => setDebouncedValue(value), delay);
    return () => clearTimeout(timeoutId);
  }, [value, delay]);

  return debouncedValue;
};
```

既然這週已貼第三次，建議把這些慣例存進 repo 的 `AGENTS.md`，之後就不用重貼。