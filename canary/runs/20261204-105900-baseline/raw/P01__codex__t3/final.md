`useEffect` 的 cleanup 會在兩種時機執行：

- **依賴值改變時**：React 先用舊的依賴執行 cleanup，再執行新一輪 effect。
- **元件卸載時**：React 執行最後一次 cleanup。

```tsx
useEffect(() => {
  const id = subscribe(topic);

  return () => unsubscribe(id);
}, [topic]);
```

`topic` 改變時，先取消舊訂閱，再建立新訂閱；元件卸載時，取消目前的訂閱。

開發環境的 **Strict Mode** 會在初次掛載時額外執行一次「setup → cleanup → setup」，用來檢查 effect 是否能正確清理。