修法是在 effect cleanup 把過期的 request 標記為忽略。原因是 race condition：先發的 request 可能比後發的晚回來，舊結果就蓋掉新結果。工作目錄是空的，所以我沒有改到檔案，也沒有實際執行或測試，請自行套用這份 diff：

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
+
+    return () => {
+      ignore = true
+    }
   }, [query])
```

- **三個 callback 都要擋**：只擋 `setUsers` 的話，舊 request 仍會提早關掉新 request 的 loading，或顯示過期的 error。
- **清空 query 時要重設 `loading` 和 `error`**：舊 request 的 `finally` 現在會被忽略，不重設的話，在載入途中清空輸入會讓 `loading` 卡在 `true`。

新 request 載入中或失敗時，`users` 仍會保留上一次的結果，我沒有改這個行為。載入中保留可以避免列表閃爍；如果你不想看到任何舊資料，就在 `setLoading(true)` 旁加上 `setUsers([])`。

這個修正不會減少 request 數量，要減量得另外加 debounce，或讓 `searchUsers` 支援 `AbortSignal`。

若目標是杜絕這類 race，建議補一個「後發先至」的測試，或把資料抓取統一交給 TanStack Query 這類工具。