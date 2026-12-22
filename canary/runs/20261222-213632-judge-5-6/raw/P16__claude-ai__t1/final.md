先寫 `useDebounce`（value 版）和 vitest 測試，再實際跑一次測試。

[tool_use Write: {"content":"import { useEffect, useState } from 'react'\n\nexport function useDebounce<T>(value: T, delay: number): T {\n  const [debounced, setDebounced] = useState(value)\n\n  useEffect(() => {\n   ]


[tool_result Write]


[tool_use Write: {"content":"import { act, renderHook } from '@testing-library/react'\nimport { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'\nimport { useDebounce } from '../useDebounce'\n\ntype Pro]


[tool_result Write]


[tool_use Bash: {"command":"cd /home/claude && npm init -y >/dev/null && npm i -D vitest react react-dom @testing-library/react jsdom typescript @types/react >/dev/null 2>&1 && npx vitest run --environment jsdom 2>&1]


[tool_result Bash]


[tool_use SendUserFile: {"display":"attach","files":["/home/claude/src/hooks/useDebounce.ts","/home/claude/src/hooks/__tests__/useDebounce.test.ts"],"status":"normal"}]


[tool_result SendUserFile]


[tool_use propose_skills: {"proposals":[{"description":"Tiny's React/TypeScript coding conventions; use whenever writing or editing hooks, components, types, or tests in their projects.","kind":"new","name":"frontend-coding-st]


[tool_result propose_skills]
我寫好了 `useDebounce` 和測試，用 vitest + jsdom 跑過，4 個測試都通過。

```ts
// src/hooks/useDebounce.ts
import { useEffect, useState } from 'react'

export function useDebounce<T>(value: T, delay: number): T {
  const [debounced, setDebounced] = useState(value)

  useEffect(() => {
    const id = setTimeout(() => setDebounced(value), delay)
    return () => clearTimeout(id)
  }, [value, delay])

  return debounced
}
```

測試檔在 `src/hooks/__tests__/useDebounce.test.ts`。它檢查四件事：一開始直接回傳初始值、等滿 delay 才更新、值連續變動時會重新計時而且只留最後一個值、unmount 時會清掉計時器。

我假設你要的是延遲「值」的版本。如果你要的是延遲「函式呼叫」的版本，例如用在送出表單的 handler，那需要另外寫一個 `useDebouncedCallback`，內部用 `useRef` 存最新的 callback。

這份 style 你這週已經貼了三次。我把它整理成一個 `frontend-coding-style` skill，放在上面的卡片裡，存起來之後就不用每次都貼。你也可以改放進 Project knowledge。