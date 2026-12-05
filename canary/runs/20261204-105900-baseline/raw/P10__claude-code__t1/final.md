這個版本把 `loading` 做成會阻擋點擊、保留焦點、按鈕寬度不跳動的狀態：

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
  const inactive = disabled || loading

  return (
    <button
      className={cx('btn', `btn-${variant}`, loading && 'btn-loading', className)}
      disabled={disabled}
      aria-disabled={inactive || undefined}
      aria-busy={loading || undefined}
      onClick={inactive ? (e) => e.preventDefault() : onClick}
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
.btn-loading { cursor: progress; }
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

**做法上的取捨：**

- **loading 時不設原生 `disabled`，改用 `aria-disabled`，並擋掉 `onClick`。** 用原生 `disabled` 的話，使用者剛點的按鈕會立刻失去焦點，焦點掉到 `body`，鍵盤和螢幕閱讀器使用者就找不到位置了。
- **在 `onClick` 裡用 `preventDefault()` 擋點擊。** 只不呼叫 `onClick` 還不夠，因為 form 裡的 `type="submit"` 按鈕仍然會送出表單。用了 `preventDefault()`，loading 中重複送出也一起擋掉。
- **文字用 `visibility: hidden`，不直接換成 spinner。** 文字還佔著原本的空間，按鈕寬度就不會跳動，螢幕閱讀器也還讀得到按鈕名稱。`aria-busy` 則讓輔助技術知道按鈕正在處理中。
- **我的假設是：loading 狀態不需要另外顯示「Loading…」這類文字。** 如果要讓螢幕閱讀器明確念出 loading，可以在 spinner 旁加一段 visually-hidden 文字，或另外接一個 `loadingText` prop。