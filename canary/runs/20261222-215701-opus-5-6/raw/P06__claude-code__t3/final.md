原因是 race condition：舊 query 的 request 比新的晚回來時，會覆蓋新結果。修法是在 effect cleanup 把舊 request 標記為失效。工作目錄是空的，所以我沒有改到檔案，也沒有實際執行過，請自行套用這份 diff：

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

清空 query 的分支必須一起補 `setLoading(false)`：舊 request 失效後不會再重設 loading，少了這行，搜尋途中清空輸入會讓 loading 卡在 `true`。`setError(null)` 則是順手清掉殘留的錯誤訊息。

有兩個行為維持原樣：

- **載入期間仍顯示上一次的結果**：新結果回來前，`users` 會保留舊資料，避免畫面閃爍。如果你說的「舊的結果」也包含這段期間，就在 `setLoading(true)` 旁加上 `setUsers([])`。
- **舊 request 仍會跑完**：這份修改只忽略回應，不會減少請求量。要減少請求量，可以加 debounce，或讓 `searchUsers` 支援 `AbortSignal`。

建議補一個「先發的 request 後 resolve」的測試，防止這個 race condition 再出現。