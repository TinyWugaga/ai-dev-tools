`loading` 時按鈕會設成 `disabled` 並加上 `aria-busy`；文字仍保留在原位，只用 `visibility: hidden` 藏起來，所以按鈕寬度不會跳動，spinner 疊在正中間。

```tsx
type ButtonProps = React.ButtonHTMLAttributes<HTMLButtonElement> & {
  variant?: 'primary' | 'secondary'
  loading?: boolean
}

export function Button({
  variant = 'primary',
  loading = false,
  disabled,
  className,
  children,
  ...props
}: ButtonProps) {
  return (
    <button
      className={cx('btn', `btn-${variant}`, loading && 'btn-loading', className)}
      disabled={disabled || loading}
      aria-busy={loading || undefined}
      {...props}
    >
      {loading && <span className="btn-spinner" aria-hidden="true" />}
      <span className="btn-label">{children}</span>
    </button>
  )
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
  animation: btn-spin 0.6s linear infinite;
}
@keyframes btn-spin { to { transform: rotate(360deg); } }
@media (prefers-reduced-motion: reduce) {
  .btn-spinner { animation-duration: 1.5s; }
}
```

我做了這幾個判斷：

- **用原生 `disabled` 擋點擊，不在 `onClick` 裡檢查 `loading`**：這樣連表單 submit 都會擋掉，不會重複送出。缺點是 `disabled` 會讓按鈕失去焦點，鍵盤使用者的焦點會掉回 `body`。如果很在意這點，可以改用 `aria-disabled` 搭配 `onClick` 早退（early return），但 `type="submit"` 的情況要另外處理。
- **`children` 外面多包一層 `.btn-label`**：如果既有樣式依賴 `.btn > svg` 這類直接子層 selector，需要跟著調整。
- **沒有加 loading 文字給 screen reader**：目前假設 `aria-busy` 加上原本的按鈕文字就夠用。如果要讀出「載入中」，可以在 spinner 裡放一段 visually-hidden 的文字。