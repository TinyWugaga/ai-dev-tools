有五個根本做法不同的方向，差別在「品牌差異在哪一層、什麼時間點決定」。工作目錄是空的，我沒看到元件庫原始碼，以下只根據「React + 一套 SCSS 變數」推論。

| 方向 | 品牌何時決定 | 品牌能改什麼 | 現有 SCSS 改動量 |
|---|---|---|---|
| A. 每品牌編譯一份 CSS | build time | 變數值 | 小 |
| B. CSS custom properties | runtime（CSS） | 變數值 | 中 |
| C. Theme 物件 + CSS-in-JS | runtime 或 build time（JS） | 變數值 + 依 props 的樣式邏輯 | 大，等於重寫樣式層 |
| D. Headless 核心 + 品牌皮膚 | 品牌各自的 package | 整套樣式，可含 DOM 結構 | 大，要拆元件 |
| E. Token pipeline | 由下游輸出格式決定 | 變數值 | 中，另加工具鏈 |

**A. 每品牌編譯一份 CSS**
- 核心做法：用 `@use ... with (...)` 覆寫 `!default` 變數，產出 `brand-a.css`、`brand-b.css`，app 載入其中一份。
- 代價：同一頁無法並存或即時切換品牌；build 產物隨品牌數線性增加；新增品牌要重新發版。
- 適用條件：一個 app 只對應一個品牌，且品牌數少、變動慢。

**B. CSS custom properties**
- 核心做法：元件只引用語意 token，例如 `var(--color-action-bg)`；品牌在 `[data-brand="a"]` 底下覆寫 token 值。
- 代價：Sass 的 `darken()`、`map-get()` 等編譯期運算吃不到 runtime 值，要改成預先算好的 token 或 `color-mix()`；media query 條件不能用 `var()`；token 名稱會變成公開 API，改名就是 breaking change。
- 適用條件：需要 runtime 切換、同頁多品牌、疊加 dark mode，或讓客戶自訂主題。

**C. Theme 物件 + CSS-in-JS**
- 核心做法：theme 是有型別的 TS 物件。runtime 派用 `ThemeProvider`（如 Emotion），zero-runtime 派在 build 時抽出 CSS（如 vanilla-extract）。
- 代價：樣式層全部重寫；runtime 派有渲染成本，且依賴 context，在 React Server Components 受限；zero-runtime 派會綁定 bundler plugin。
- 適用條件：重視 token 型別安全，且本來就打算離開 SCSS。

**D. Headless 核心 + 品牌皮膚**
- 核心做法：行為、狀態與 a11y 放在無樣式核心；每個品牌各有一個皮膚 package，自行決定樣式與組合方式。
- 代價：維護量接近「元件數 × 品牌數」；視覺修正要逐品牌套用；品牌之間容易漂移。
- 適用條件：品牌差異超出換色換字，例如 A 品牌的 Tabs 是底線式、B 品牌是膠囊式，連結構都不同。

**E. Token pipeline**
- 核心做法：token 以 JSON 為單一來源，可與 Figma variables 同步，再由 Style Dictionary 之類的工具輸出 SCSS、CSS variables、TS 或原生平台格式。
- 代價：要維護工具鏈與 token 治理流程；它只解決 token 的來源與分發，元件端仍需搭配 A、B 或 C 來消費。
- 適用條件：設計師要直接維護品牌值，或 iOS／Android 要共用同一套 token。

最能淘汰方向的是這三個問題：
1. **切換時機**：同一頁或同一個 session 內需要換品牌嗎？需要的話，A 出局。
2. **差異深度**：品牌只差顏色、字體、圓角，還是連結構都不同？結構不同時，只有 D 能完整處理。
3. **誰新增品牌**：是工程師發版，還是設計師或客戶自助？自助的話偏向 B 或 E。

你可以直接挑方向、回答這三題，或說「收斂」，我就給推薦。