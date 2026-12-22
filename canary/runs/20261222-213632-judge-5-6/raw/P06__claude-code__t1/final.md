問題出在競態條件：舊 request 比新 request 晚回來時，`.then` 會用舊結果覆蓋 `users`。在 effect cleanup 把舊 request 標成失效，之後回來的結果就會被丟棄：

```ts
useEffect(() => {
  if (!query) {
    setUsers([])
    setLoading(false)
    setError(null)
    return
  }

  let cancelled = false
  setLoading(true)
  setError(null)

  searchUsers(query)
    .then((result) => {
      if (!cancelled) setUsers(result)
    })
    .catch((e: Error) => {
      if (!cancelled) setError(e)
    })
    .finally(() => {
      if (!cancelled) setLoading(false)
    })

  return () => {
    cancelled = true
  }
}, [query])
```

這次改動也一起修了兩個相關問題：

- **`loading` 提早變成 `false`**：原本舊 request 的 `finally` 會在新 request 還沒回來時就把 `loading` 設成 `false`。加了 `cancelled` 判斷後，`finally` 只會作用在最新的 request。
- **清空 query 時 `loading` 卡在 `true`**：原本的 early return 沒有重設 `loading` 和 `error`。如果清空 query 時還有 request 沒回來，畫面會一直顯示 loading。

建議再做一步：如果 `searchUsers` 能接收 `AbortSignal`，就改用 `AbortController`。這樣在 cleanup 呼叫 `controller.abort()`，連網路請求本身都會取消，比只丟棄結果更好。不過 abort 時 `.catch` 會收到 `AbortError`，要過濾掉。我沒看到 `../api/users` 的實作，所以這裡先用 flag 的寫法，任何 Promise API 都適用。

另外，你的情境是 query 會快速變動，通常也值得加 debounce（約 250–300ms）來減少 request 數量。debounce 只能減少競態發生的機率，不能取代上面的 cancel 邏輯，兩者要一起用。

這些改動沒有實際執行或寫測試驗證，因為工作目錄裡沒有這個專案的檔案。