`useEffect` 回傳的 cleanup 會在兩種情況執行：

- 依賴值改變時：React 先用舊值執行 cleanup，再用新值執行 effect。
- 元件卸載時：執行最後一次 cleanup。

開發環境若啟用 `StrictMode`，React 初次掛載時會額外執行一次「effect → cleanup → effect」，用來檢查清理邏輯是否完整。〔React 官方文件〕(https://react.dev/reference/react/useEffect)