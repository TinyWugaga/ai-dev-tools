用 effect cleanup 標記過期請求，讓舊請求的成功、失敗與 `finally` 都不能覆蓋目前狀態：

```ts
import { useEffect, useState } from 'react'
import { searchUsers, type User } from '../api/users'

export function useUserSearch(query: string) {
  const [users, setUsers] = useState<User[]>([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<Error | null>(null)

  useEffect(() => {
    let active = true

    if (!query) {
      setUsers([])
      setLoading(false)
      setError(null)
      return () => {
        active = false
      }
    }

    setLoading(true)
    setError(null)

    searchUsers(query)
      .then((result) => {
        if (active) setUsers(result)
      })
      .catch((e: Error) => {
        if (active) setError(e)
      })
      .finally(() => {
        if (active) setLoading(false)
      })

    return () => {
      active = false
    }
  }, [query])

  return { users, loading, error }
}
```

query 改變時，React 會先清理前一次 effect；舊請求即使之後完成，也不會更新結果。