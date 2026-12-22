

[…此段 150 字在從瀏覽器傳回時被擴充套件的隱私過濾攔截，未取得…]

 'secondary'
  loading?: boolean
}

export function Button({
  variant = 'primary',
  loading = false,
  disabled,
  className,
  children,
  ...props

[…此段 300 字在從瀏覽器傳回時被擴充套件的隱私過濾攔截，未取得…]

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
  vertical-align: -0.125em;
  animation: btn-spin 0.6s linear infinite;
}

@keyframes btn-spin {
  to { transform: rotate(360deg); }
}
```

我做了兩個假設：

- **用原生 `disabled` 擋點擊。** 這樣最簡單，也不必另外攔 `onClick`。缺點是按鈕會失去 focus，鍵盤使用者送出表單後，focus 會掉回 `body`。如果你在意這點，我建議改成 `aria-disabled={loading}`，再在 `onClick` 開頭加上 `if (loading) return`。
- **spinner 加在文字前面。** 這樣按鈕寬度會在 loading 時變大。如果要寬度固定，可以把 spinner 改成 `position: absolute` 疊在按鈕中央，同時把 `children` 設成 `visibility: hidden`。