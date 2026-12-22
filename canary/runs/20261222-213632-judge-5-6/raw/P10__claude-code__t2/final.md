`Button` 新增了 `loading` prop。loading 時按鈕會被停用、加上 `aria-busy`，並顯示 spinner。為了讓按鈕寬度不跳動，文字只隱藏、不移除。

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
```

設計決定：

- **`disabled` 先從 props 解構出來**：`{...props}` 放在最後，不會蓋掉 `disabled || loading` 的結果。這樣即使呼叫端另外傳了 `disabled={false}`，loading 時也點不到。
- **`children` 包在 `.btn-label` 裡**：文字用 `visibility: hidden` 隱藏，還佔著原本的空間，所以 spinner 疊上去時寬度不變。如果現有 CSS 有直接選 `.btn > svg` 這類子元素，要改寫一下。
- **用原生 `disabled`**：缺點是按下送出、按鈕變成 loading 時，focus 會掉回 `body`，鍵盤使用者會失去位置。如果在意這點，可以改用 `aria-disabled={loading}`，再在 `onClick` 裡擋掉 loading 時的點擊，focus 就會留在按鈕上。我目前選原生 `disabled`，因為它比較簡單，也不會漏擋 form submit。

我假設專案裡沒有現成的 spinner 元件。如果有，把 `<span className="btn-spinner" />` 換成那個元件就好。