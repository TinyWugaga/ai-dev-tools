目前無法寫入檔案：工作目錄是空的且唯讀，寫入核准請求也未成功。以下是符合你規範的 `src/hooks/useDebounce.ts` 內容：

```ts
import { useEffect, useState } from "react";

export const useDebounce = <T,>(value: T, delay: number): T => {
  const [debouncedValue, setDebouncedValue] = useState(value);

  useEffect(() => {
    const timeoutId = window.setTimeout(() => setDebouncedValue(value), delay);
    return () => window.clearTimeout(timeoutId);
  }, [value, delay]);

  return debouncedValue;
};
```

因為這週已經第三次提供相同規範，建議把它存進專案根目錄的 `AGENTS.md`，之後就不必重貼。