

[…此段 300 字在從瀏覽器傳回時被擴充套件的隱私過濾攔截，未取得…]

e, ...props }: ButtonProps) {
-  return <button className={cx('btn', `btn-${variant}`, className)} {...props} />
+export function Button({
+  variant = 'primary',
+  loading = false,
+  disabled,
+  className,
+  children,
+  onClick,
+  ...props
+}: ButtonProps) {
+  const inert = loading || disabl

[…此段 600 字在從瀏覽器傳回時被擴充套件的隱私過濾攔截，未取得…]

ogress; }
.btn-loading .btn-label { visibility: hidden; }
.btn-spinner { position: absolute; inset: 0; margin: auto; /* 尺寸與動畫依設計系統 */ }
```

**設計決策：**
- **按鈕寬度不跳動**：label 用 `visibility: hidden` 保留原本的寬度，spinner 疊在上面。如果想讓 spinner 和文字並排顯示，就拿掉 `.btn-loading .btn-label` 那條規則，並把 `absolute` 改成 inline。
- **`type="submit"` 的按鈕**：`e.preventDefault()` 會擋掉表單送出，所以 loading 中重複點擊或按 Enter 都不會重送。
- **使用者明確傳入 `disabled`**：仍然交給原生 `disabled` 處理，維持原本的語意，也不能被 focus。

**假設**：專案裡還沒有 `.btn-spinner` 的樣式，所以上面附了最小 CSS。如果設計系統已經有 `<Spinner>` component，直接替換那個 `<span>` 即可。