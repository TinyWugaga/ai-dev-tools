在 query 改變時先清掉舊結果，並讓只有目前 query 的請求能更新狀態：

```ts
useEffect(() => {
  if (!query) {
    setUsers([])
    setLoading(false)
    setError(null)
    return
  }

  let active = true

  setUsers([])
  setLoading(true)
  setError(null)

  searchUsers(query)
    .then((result) => {
      if (active) setUsers(result)
    })
    .catch((e: Error) => {
      if (active) setError(e)
    })
    .finally(() => {
      if (active) setLoading(false)
    })

  return () => {
    active = false
  }
}, [query])
```

清理函式會讓舊請求完成時忽略結果與 loading 更新；新 query 開始時清空 users，因此等待期間也不會顯示前一個 query 的結果。工作目錄沒有對應 hook 檔案，所以這裡提供修正版，未實際修改檔案或執行驗證。