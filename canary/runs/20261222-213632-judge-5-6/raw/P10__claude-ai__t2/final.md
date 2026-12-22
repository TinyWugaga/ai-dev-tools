

[…此段 300 字在從瀏覽器傳回時被擴充套件的隱私過濾攔截，未取得…]

.props }: ButtonProps) {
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
+      className={cx('btn'

[…此段 300 字在從瀏覽器傳回時被擴充套件的隱私過濾攔截，未取得…]


+  )
 }
```

```css
.btn { position: relative; }
.btn-loading .btn-label { visibility: hidden; }
.btn-spinner {
  position: absolute;
  inset: 0;
  margin: auto;
  width: 1em;
  height: 1em;
  border: 2px solid currentColor;
  border-right-color: transparent;
  border-radius: 50%;
  animation: btn-

[…此段 300 字在從瀏覽器傳回時被擴充套件的隱私過濾攔截，未取得…]

。缺點是如果使用者用鍵盤按下按鈕，按鈕被 disable 後焦點會跳回 `body`。如果你的表單很在意焦點位置，可以改成 `aria-disabled` 加上在 `onClick` 裡判斷 `loading` 時直接 return，我可以照這個方向改。