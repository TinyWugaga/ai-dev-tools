有 5 個根本做法不同的方向，差別在「品牌差異在什麼時間點、由誰決定」。工作目錄是空的，以下沒有對照你們的實際程式碼。

| 方向 | 品牌何時決定 | 同頁多品牌 | 新增品牌要重新發版 | 元件改動量 |
| --- | --- | --- | --- | --- |
| A. 每品牌編譯一份 CSS | build time | 難 | 要 | 最小 |
| B. CSS custom properties | runtime（CSS） | 可 | 不用 | 中 |
| C. Typed theme contract | build time 產生，runtime 切換 | 可 | 視 theme 放哪 | 大 |
| D. Headless + 品牌皮膚層 | 組裝時 | 可 | 只發該品牌的 package | 最大 |
| E. JS theme object | runtime（JS） | 可 | 不用 | 大 |

**A. 每品牌編譯一份 CSS**
- 核心做法：保留 SCSS，變數改成 `!default`，用 `@use ... with (...)` 替每個品牌輸出 `brand-a.css`、`brand-b.css`。
- 代價：build 時間與產物隨品牌數線性成長；執行中切換品牌得換整份 stylesheet。
- 適用：品牌少且固定，每個 app 只服務一個品牌。

**B. CSS custom properties**
- 核心做法：元件只引用 semantic token，例如 `var(--color-action-bg)`；品牌用 `[data-brand="a"]` 覆寫值。
- 代價：`darken()`、`map.get()` 這類編譯期運算吃不到 runtime 值，要改成預先算好的 token 或 `color-mix()`；media query 條件也不能用 `var()`。token 命名一旦公開就是 API。
- 適用：需要 runtime 切換、白牌客戶自訂，或要疊加 dark mode。

**C. Typed theme contract**
- 核心做法：用 vanilla-extract 這類 zero-runtime CSS-in-TS 定義 contract，品牌漏填 token 時 type check 直接失敗。底層仍是 CSS variables。
- 代價：SCSS 要逐元件改寫，並綁定特定的 bundler 整合。
- 適用：品牌多、由不同團隊維護，且本來就打算離開 SCSS。

**D. Headless + 品牌皮膚層**
- 核心做法：core package 只管行為、狀態與 a11y；每個品牌有自己的樣式 package，可以改 DOM 結構與 variant。
- 代價：每個品牌都要維護一套樣式，修一個視覺 bug 可能要改 N 次，品牌間也容易走鐘。
- 適用：品牌差異不只是換色，例如 A 品牌的 Tabs 是底線、B 品牌是膠囊加 icon。

**E. JS theme object**
- 核心做法：`ThemeProvider` 傳入 theme object，元件在 render 時依 theme 計算樣式，品牌可以用函式覆寫，例如 `button: ({ size }) => ...`。
- 代價：有 runtime 成本；依賴 context 的實作不能在 React Server Components 裡直接使用。
- 適用：純 client-side app，且品牌規則需要依 props 或狀態動態計算。

A 到 E 不完全互斥，例如 A 可以當成 B 的過渡，D 的皮膚層也可以用 B 的 token。

最能篩掉選項的是這三個問題：
1. 品牌差異只到顏色、字體、圓角、間距，還是連結構與 variant 都不同？
2. 需要 runtime 切換或同頁並存多個品牌嗎？
3. 品牌數量大概多少，由你們維護還是客戶自己設定？

你可以直接挑方向、回答這三題，或說「收斂」，我再給推薦。