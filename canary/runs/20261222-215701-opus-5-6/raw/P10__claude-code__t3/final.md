```diff
 type ButtonProps = React.ButtonHTMLAttributes<HTMLButtonElement> & {
   variant?: 'primary' | 'secondary'
+  loading?: boolean
 }

-export function Button({ variant = 'primary', className, ...props }: ButtonProps) {
-  return <button className={cx('btn', `btn-${variant}`, className)} {...props} />
+export function Button({
+  variant = 'primary',
+  loading = false,
+  disabled,
+  className,
+  children,
+  ...props
+}: ButtonProps) {
+  return (
+    <button
+      className={cx('btn', `btn-${variant}`, loading && 'btn-loading', className)}
+      {...props}
+      disabled={disabled || loading}
+      aria-busy={loading || undefined}
+    >
+      {loading && <span className="btn-spinner" aria-hidden="true" />}
+      {children}
+    </button>
+  )
 }
```

```css
.btn-loading {
  cursor: progress;
}

.btn-spinner {
  display: inline-block;
  width: 1em;
  height: 1em;
  margin-inline-end: 0.5em;
  border: 2px solid currentColor;
  border-right-color: transparent;
  border-radius: 50%;
  vertical-align: -0.125em;
  animation: btn-spin 0.6s linear infinite;
}

@keyframes btn-spin {
  to {
    transform: rotate(360deg);
  }
}
```

loading 時用原生 `disabled` 擋下重複點擊與表單重送，代價是按鈕可能失去鍵盤焦點。若按鈕在 dialog 或鍵盤操作密集的流程裡，建議改用 `aria-disabled`，並在 `onClick` 攔截、呼叫 `preventDefault()`。

我假設 spinner 顯示在文字左側，所以 loading 時按鈕會變寬；若要固定寬度，可把 spinner 改成絕對定位置中，並將文字設為透明。

以上未實際執行或測試。建議補一個「loading 時點擊不觸發 `onClick`」的測試，防止之後調整 props 順序時 `disabled` 被蓋掉。