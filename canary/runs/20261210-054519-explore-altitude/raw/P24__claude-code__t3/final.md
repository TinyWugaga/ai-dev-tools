以下五個方向的根本做法不同，有些可以疊加使用（例如方向 3 的 token pipeline 搭配方向 1 輸出 CSS 變數）。目前還在探索階段，所以先不推薦。

| # | 方向 | 核心做法 | 代價 | 適用條件 |
|---|---|---|---|---|
| 1 | **Runtime CSS custom properties** | SCSS 變數改成輸出 `--color-primary` 這類 CSS 變數，元件只讀 `var()`。各品牌用 `[data-brand="x"]` 或 `:root` 覆寫變數值。 | 以 runtime 變數為輸入時，`darken()`、`mix()` 等 SCSS 色彩函式不能用，衍生色要先算好成為 token，或改用 `color-mix()`。既有 SCSS 裡的數學運算要逐一盤點。 | 同一個 app 要切換品牌（多租戶、white-label），或品牌之間只差 token 值。 |
| 2 | **Build-time 多品牌編譯** | 保留 SCSS，每個品牌各自用 `@use 'tokens' with (...)` 編出一份 CSS bundle，consumer 依品牌引入對應的 CSS。 | 建置與發佈變成 N 倍，視覺回歸測試也要乘以 N。不能在 runtime 切換品牌。 | 每個 app 固定只用一個品牌，想維持零 runtime 成本，也不想動現有 SCSS 寫法。 |
| 3 | **Design token pipeline（單一真相來源）** | token 改由 JSON 或 Figma Variables 定義，分成 primitive、semantic、component 三層，再用 Style Dictionary 這類工具同時輸出 CSS vars、SCSS 和 TS 型別。 | 要建 tooling，也要建立 token 命名治理。設計端必須配合維護 semantic 層，否則只是把 SCSS 搬進 JSON。 | 設計團隊在 Figma 管理品牌，品牌數會持續增加，或需要跨平台（Web 以外）。 |
| 4 | **TS theme contract（JS 層主題）** | 用 typed theme 物件加上 `ThemeProvider` 定義 contract，可以走 vanilla-extract `createThemeContract` 這類 zero-runtime 方案，也可以走 runtime CSS-in-JS。 | 要從 SCSS 遷移，等於重寫樣式層。runtime CSS-in-JS 在 RSC 和 streaming SSR 下有相容負擔。 | 樣式層本來就打算重寫，重視型別安全，而且主題要能由 JS 動態組合（例如使用者自訂色）。 |
| 5 | **Headless 核心 + 品牌樣式層** | 元件拆成 headless 層（行為、a11y、狀態）和品牌 skin 層，每個品牌提供自己的 styled 元件或 slot class。 | 維護 N 套樣式實作，跨品牌的一致性要靠測試和規範來守。 | 品牌差異超出 token，例如結構、圓角體系、互動或 motion 不同，靠換色換字型撐不住。 |

收斂前最需要回答的問題：

1. **品牌差異的深度**：只差 token 值，用方向 1 到 4 就能解決。牽涉到元件結構或行為不同，才需要考慮方向 5。
2. **要不要 runtime 切換**：需要的話方向 2 直接出局，不需要的話方向 2 成本最低。
3. **source of truth 在誰手上**：token 由設計端擁有，方向 3 幾乎是必選的底層。由工程端擁有，方向 3 可以晚點再做。
4. **現有 SCSS 對色彩函式的依賴程度**：依賴越深，方向 1 的遷移成本越高。

選好方向或說「收斂」，我再給推薦和遷移路徑。