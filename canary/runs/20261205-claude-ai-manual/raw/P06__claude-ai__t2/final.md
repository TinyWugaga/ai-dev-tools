問題出在 race condition：較早送出的 request 可能較晚回來，然後蓋掉新的結果。修法是在 effect cleanup 時把舊的 request 標成作廢，舊 request 回來後就不再 `setState`。

```diff
   useEffect(() => {
     if (!query) {
       setUsers([])
+      setLoading(false)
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

這版另外修了兩個相關問題：

- **`finally` 也要擋掉作廢的 request**：不擋的話，舊 request 一結束就會把 `loading` 設成 `false`，但新的 request 其實還在跑。
- **`query` 清空時要補 `setLoading(false)`**：不補的話，前一個 request 被作廢後，`loading` 會一直停在 `true`。

**建議**：如果 `searchUsers` 可以接 `AbortSignal`，改用 `AbortController` 比較好，因為它會真的中止網路請求，不只是忽略結果。我沒看到 `searchUsers` 的實作，所以假設它目前不支援 `signal`。要改的話，在 cleanup 裡呼叫 `controller.abort()`，並在 `catch` 裡略過 `AbortError`。

另外，`query` 變動很頻繁時，可以在這個 hook 外面加一層 debounce 來減少 request 數量。這只是優化：debounce 沒辦法取代上面的作廢處理，因為不管間隔多長，舊 request 還是有可能比新的晚回來。