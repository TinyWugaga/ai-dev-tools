問題出在 race condition：舊請求比新請求晚回來時，`setUsers` 會用舊結果蓋掉新結果。修法是在 effect cleanup 把上一輪標成過期，回來的結果直接丟掉。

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

除了主要的 race 問題，順手修了兩個相關的 bug：

- **`loading` 卡在 true**：加了 `ignore` 之後，如果請求還沒回來就把 query 清空，被丟棄的那一輪不會再執行 `setLoading(false)`。所以 empty 分支要自己重設 `loading`，順便也清掉 `error`。
- **`finally` 也要檢查 `ignore`**：不檢查的話，舊請求先 resolve 時會把 `loading` 設成 false，但新請求其實還在跑。

**建議再往前一步：** 如果 `searchUsers` 能接 `AbortSignal`，改用 `AbortController`，在 cleanup 裡呼叫 `controller.abort()`，把過期請求直接取消，不只是忽略結果。這樣可以省掉沒用的網路請求，後端也少一些負載。這要改 `api/users` 的 signature，我沒看到那份檔案，所以先用 `ignore` flag，不動 API。

另一個建議：query 是跟著打字即時變動的話，加 debounce（例如 250ms）可以大幅減少請求數。不過 debounce 只能減少請求，解決不了 race condition，上面的 `ignore` 檢查還是要保留。