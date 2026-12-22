修正重點是把結果綁定到 query：query 一變，立即隱藏舊結果；清理 effect 後，舊請求的回應也不會覆蓋新結果。

```ts
import { useEffect, useState } from 'react'
import { searchUsers, type User } from '../api/users'

type SearchState = {
  query: string
  users: User[]
  loading: boolean
  error: Error | null
}

export function useUserSearch(query: string) {
  const [state, setState] = useState<SearchState>({
    query: '',
    users: [],
    loading: false,
    error: null,
  })

  useEffect(() => {
    let active = true

    if (!query) {
      setState({ query, users: [], loading: false, error: null })
      return () => {
        active = false
      }
    }

    setState({ query, users: [], loading: true, error: null })

    searchUsers(query)
      .then((users) => {
        if (active) setState({ query, users, loading: false, error: null })
      })
      .catch((error: Error) => {
        if (active) setState({ query, users: [], loading: false, error })
      })

    return () => {
      active = false
    }
  }, [query])

  if (state.query !== query) {
    return { users: [], loading: Boolean(query), error: null }
  }

  return { users: state.users, loading: state.loading, error: state.error }
}
```

工作區目前沒有對應檔案可直接修改，所以提供可替換的 hook 實作；未執行測試。