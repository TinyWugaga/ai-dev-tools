`useEffect` 的 cleanup 會在以下時機執行：

- **依賴值改變時**：先執行上一輪 effect 的 cleanup，再執行新一輪 effect。
- **元件卸載時**：執行最後一輪 effect 回傳的 cleanup。
- **React Strict Mode 開發環境**：初次掛載時會額外執行一次「setup → cleanup → setup」，用來檢查 effect 是否能正確清理。

```tsx
useEffect(() => {
  const id = setInterval(tick, 1000);

  return () => clearInterval(id);
}, [tick]);
```

依賴是空陣列時，cleanup 通常在卸載時執行；若啟用 Strict Mode，開發環境還會有上述額外清理。