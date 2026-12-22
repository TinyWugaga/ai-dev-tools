加上 `loading` prop，loading 時停用按鈕、保留原寬度並疊上 spinner（未實際執行或跑過型別檢查）：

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
+      <span className="btn-content">{children}</span>
+    </button>
+  )
 }
```

```css
.btn { position: relative; }
.btn-content { display: inline-flex; align-items: center; gap: inherit; }
.btn-loading .btn-content { opacity: 0; }
.btn-spinner {
  position: absolute;
  inset: 0;
  margin: auto;
  width: 1em;
  height: 1em;
  border: 2px solid currentColor;
  border-right-color: transparent;
  border-radius: 50%;
  animation: btn-spin 0.6s linear infinite;
}
@keyframes btn-spin { to { transform: rotate(360deg); } }
```

- **文字用 `opacity: 0` 隱藏**：按鈕寬度不會跳動，accessible name 也會保留；用 `visibility: hidden` 會讓按鈕失去名稱。
- **原生 `disabled` 的代價**：能擋住點擊與表單重複送出，但按鈕若正有焦點，鍵盤使用者可能會丟失焦點位置。若這點重要，改用 `aria-disabled` 並自行攔截 `onClick`，代價是 submit 也要一起處理。
- **DOM 多了一層 `.btn-content`**：現有樣式若依賴 `.btn > svg` 這類直接子選擇器，需要跟著調整。

我假設專案用的是全域 CSS class，且 `.btn` 沒有其他 `position` 設定。