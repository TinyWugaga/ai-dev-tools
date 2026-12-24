問題出在 race condition：`query` 連續變動時，每次都會發出一個 request，但沒有任何機制丟掉過期的回應。先送出的 request 如果比較晚回來，就會用舊結果覆蓋新結果。另一個問題是：舊 request 的 `finally` 會把 `loading` 設成 `false`，這時最新的 request 其實還沒回來。

修法是在 effect cleanup 時把這次的 request 標記為過期，`then`、`catch`、`finally` 都先檢查標記再更新 state：

```diff
   useEffect(() => {
     if (!query) {
       setUsers([])
+      setLoading(false)
+      setError(null)
       return
     }
+    let ignore = false
     setLoading(true)
     setError(null)
     searchUsers(query)
       .then((result) => {
-        setUsers(result)
+        if (!ignore) setUsers(result)
       })
       .catch((e: Error) => {
-        setError(e)
+        if (!ignore) setError(e)
       })
       .finally(() => {
-        setLoading(false)
+        if (!ignore) setLoading(false)
       })
+    return () => {
+      ignore = true
+    }
   }, [query])
```

我假設 `searchUsers` 不接受 `AbortSignal`，所以用 `ignore` flag。這個做法只會丟掉過期的回應，已送出的 request 還是會跑完。如果 `searchUsers` 可以把 `signal` 傳給 `fetch`，建議改用 `AbortController`，在 cleanup 裡呼叫 `controller.abort()`，就能真正取消 request。改用 `AbortController` 時，`catch` 要過濾掉 `AbortError`，否則每次取消都會被當成錯誤顯示。

另外，我在 `query` 清空時多加了 `setLoading(false)`。原本的寫法裡，有 request 還在跑時清空輸入框，`loading` 會一直停在 `true`。

這段修正沒有實際跑過，你手上的程式碼不在這個工作目錄裡。

建議補一個測試防止同類問題再出現：用 fake timers 控制兩個 request，讓先送出的那個比較晚 resolve，然後斷言最後顯示的是新 `query` 的結果、`loading` 正確。比較快的 request 加 debounce 也能減少打出去的 request 數，但 debounce 沒辦法取代這個修正。