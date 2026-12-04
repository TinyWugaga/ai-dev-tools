可加入 `loading` prop；載入時顯示 spinner、停用按鈕，並用 `aria-busy` 標示狀態：

```tsx
type ButtonProps = React.ButtonHTMLAttributes<HTMLButtonElement> & {
  variant?: 'primary' | 'secondary'
  loading?: boolean
}

export function Button({
  variant = 'primary',
  className,
  loading = false,
  disabled,
  children,
  ...props
}: ButtonProps) {
  return (
    <button
      className={cx('btn', `btn-${variant}`, className)}
      {...props}
      disabled={disabled || loading}
      aria-busy={loading}
    >
      {loading && <span className="btn-spinner" aria-hidden="true" />}
      {children}
    </button>
  )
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
  animation: btn-spin 0.6s linear infinite;
  vertical-align: -0.125em;
}

@keyframes btn-spin {
  to {
    transform: rotate(360deg);
  }
}
```

工作目錄沒有專案檔可直接修改；以上是可套用到你提供元件的版本。