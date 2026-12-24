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
  onClick,
  ...props
}: ButtonProps) {
  return (
    <button
      className={cx('btn', `btn-${variant}`, loading && 'btn-loading', className)}
      disabled={disabled || loading}
      aria-busy={loading || undefined}
      onClick={loading ? undefined : onClick}
      {...props}
    >
      {loading && <span className="btn-spinner" aria-hidden="true" />}
      <span className="btn-label">{children}</span>
    </button>
  )
}
```

```css
.btn-loading { position: relative; }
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
```

我做了這幾個決定：

- **loading 時用原生 `disabled`**：可以直接擋掉重複點擊，也會擋掉 form 重複 submit。缺點是按鈕會失去 focus，鍵盤使用者的焦點會跳掉。如果你們比較在意 a11y，可以改用 `aria-disabled` 加上在 handler 裡 early return，讓按鈕保持可 focus。
- **label 用 `visibility: hidden` 而不是拿掉**：按鈕寬度不會在切換 loading 時跳動，螢幕閱讀器也還是能透過 `aria-busy` 讀到原本的文字。
- **我先假設專案裡沒有現成的 spinner component**，所以用 CSS 畫一個。如果你們有 `<Spinner />`，直接替換 `btn-spinner` 那個 span 就好。