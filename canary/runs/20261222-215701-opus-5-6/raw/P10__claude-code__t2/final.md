加上 `loading` prop：loading 時停用按鈕、顯示 spinner，並保留原本的文字。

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
  to { transform: rotate(360deg); }
}
```

- **焦點：**我用原生 `disabled`，可以直接擋掉點擊與重複 submit，代價是按鈕在 loading 時可能失去鍵盤焦點。如果很在意鍵盤操作，要改用 `aria-disabled`，並自行攔截 `onClick` 與 submit。
- **寬度：**spinner 出現時按鈕會變寬。若版面不能跳動，把 spinner 改成絕對定位置中，並將文字設為透明。

以上程式碼尚未實際執行。若要防止重複送出的問題再發生，可以補一個測試，確認 `loading` 時點擊不會觸發 `onClick`。