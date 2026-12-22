原因是 race condition：較早送出的 request 若較晚回來，會覆蓋新 query 的結果。修法是在 effect cleanup 時把舊 request 標記為失效。工作目錄是空的，找不到這個檔案，所以我沒有直接改檔，以下 diff 也未經執行或測試：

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

- **三個 callback 都要擋**：只擋 `setUsers` 的話，舊 request 仍會提早關掉新 request 的 loading，或顯示過期的 error。
- **空 query 分支要重設 loading 和 error**：加上 `ignore` 後，清空輸入時進行中的 request 不會再執行 `setLoading(false)`，loading 會卡在 `true`。

新 query 載入期間，畫面仍會保留上一次的結果，這是原本的行為，我沒有更動。如果你說的「舊的結果」也包含這段期間，在 `setLoading(true)` 旁加上 `setUsers([])` 即可，代價是每次輸入列表都會閃一下空白。

這個修法只忽略過期的回應，request 照樣會送出；要減少請求量，得另外加 debounce，或讓 `searchUsers` 支援 `AbortSignal`。

若背後的目標是杜絕這類 race，建議補一個「先送出的 request 後 resolve」的測試；如果專案裡有多個類似的 hook，改用 TanStack Query 統一處理會更划算。