問題出在 race condition：舊 request 比新 request 晚回來時，`setUsers` 會覆蓋掉新結果。修法是在 effect cleanup 把舊 request 標成失效，回來的結果直接丟掉：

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

這次改動包含三件事：

- **`cancelled` flag**：`query` 一變，上一輪 effect 的 cleanup 就會跑。之後舊 request 才回來時，`then`、`catch`、`finally` 都不會動到 state。
- **`finally` 也加了判斷**：沒加的話，舊 request 一結束就會把 `loading` 設成 `false`，但新 request 其實還在跑。
- **`query` 清空時重設 `loading` 與 `error`**：原本的寫法在 request 進行中把 `query` 清空，`loading` 會一直停在 `true`。

`searchUsers` 的簽章我沒看到，所以假設它不收 `AbortSignal`。如果它能接 `signal` 並傳給 `fetch`，建議改用 `AbortController`，在 cleanup 呼叫 `controller.abort()`，這樣能真正中斷網路請求，不只是忽略結果。改用這個寫法時，`catch` 要濾掉 `AbortError`，否則中斷的請求會被設成 error。

另外，打字速度快時每個字都會發一次 request。可以在呼叫端加 debounce，例如 `useDeferredValue` 或自己寫的 `useDebounce`，不要放進這個 hook。這只會減少 request 數量，不能取代上面的 race 修正。

這段改動我沒有實際跑測試。