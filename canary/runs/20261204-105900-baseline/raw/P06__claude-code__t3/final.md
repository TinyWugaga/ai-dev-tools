問題出在 race condition：每次 `query` 變動都會發出新請求，但舊請求沒有被作廢。比較慢的舊 response 如果比較晚回來，就會覆蓋新的結果。修法是在 effect cleanup 把當次請求標記為過期，過期的 response 就不寫入 state。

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

- **`cancelled` flag**：`query` 一變，React 會先跑上一輪的 cleanup，舊請求的 `then`／`catch`／`finally` 因此全部不會寫入 state。只有最新一次請求的結果會生效。
- **空 query 分支補了 `setLoading(false)`**：加了 flag 之後，被作廢的請求不會再把 `loading` 設回 `false`。如果使用者在請求還沒回來時清空輸入框，`loading` 就會一直停在 `true`。`setError(null)` 也一起補上，避免清空後畫面還顯示舊的錯誤。

我假設 `searchUsers` 不接受 `AbortSignal`，所以用 flag。如果 `searchUsers` 底層是 `fetch`，建議改成傳 `AbortController.signal` 進去，cleanup 時呼叫 `abort()`，這樣舊請求會真的被取消，不只是忽略結果。改用 abort 時，`catch` 要排除 `AbortError`，不然取消請求會被當成錯誤顯示。

輸入很頻繁時，可以再加 debounce 減少請求數。這是效能優化，跟這次修的正確性問題無關。

這次沒有實際跑過。repo 裡找不到這個 hook，也沒有測試環境可以驗證。