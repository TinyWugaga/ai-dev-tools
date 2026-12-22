問題出在 race condition：舊的 request 比新的晚回來時，`setUsers` 會用舊結果蓋掉新結果。修法是在 effect cleanup 時把舊 request 標成作廢。

```diff
   useEffect(() => {
     if (!query) {
       setUsers([])
+      setLoading(false)
+      setError(null)
       return
     }
+    let cancelled = false
     setLoading(true)
     setError(null)
     searchUsers(query)
       .then((result) => {
-        setUsers(result)
+        if (!cancelled) setUsers(result)
       })
       .catch((e: Error) => {
-        setError(e)
+        if (!cancelled) setError(e)
       })
       .finally(() => {
-        setLoading(false)
+        if (!cancelled) setLoading(false)
       })
+    return () => {
+      cancelled = true
+    }
   }, [query])
```

這版改了兩件事：

- **`cancelled` flag**：query 一變，上一輪 effect 的 cleanup 就會先跑，所以舊 request 回來時不會再動到 `users`、`error`、`loading` 任何一個 state。
- **清空 query 時順便 reset `loading` 和 `error`**：原本的寫法在 request 還沒回來時把 query 清空，`loading` 會一直卡在 `true`；加了 flag 之後舊 request 的 `finally` 也被擋掉，問題會更明顯，所以要在清空時自己歸零。

我假設 `searchUsers` 不接受 `AbortSignal`。如果它的底層是 `fetch`，建議改成傳 `AbortController.signal` 進去，cleanup 時呼叫 `abort()`。這樣除了忽略舊結果，舊 request 本身也會被取消，打字很快時可以省掉多餘的網路請求。這種寫法要在 `catch` 裡另外排除 `AbortError`，不然 abort 會被當成錯誤寫進 `error`。

另外，如果打字很快會連發 request，可以在 hook 外面對 `query` 做 debounce。這跟 race condition 是兩件事，上面的修正不受影響。