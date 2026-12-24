先列出五個在根本做法上不同的方向。這一輪先不給推薦，等你挑方向或說「收斂」。

### 1. SCSS 變數改成 CSS custom properties，在 runtime 切換
- **核心做法**：元件 SCSS 改成引用 `var(--color-primary)`。每個品牌是一組掛在 `[data-brand="x"]` 或 class 底下的變數覆寫。整個專案只出一份 CSS，靠切 attribute 換品牌。
- **代價**：用到 `darken()`、`mix()`、`math.div()` 這類 compile-time 運算的地方會失效。這些地方要改成預先算好的色階 token，或改用 `color-mix()`（瀏覽器支援度要查）。另外要把所有變數用法 audit 一遍，分清楚哪些是品牌可覆寫的 semantic token，哪些只是內部常數。
- **適用條件**：需要 runtime 切品牌，或同一頁混用多品牌（例如嵌入式 widget），而且品牌差異主要在色彩、字體、圓角、間距。

### 2. 維持 SCSS，build time 每個品牌各出一份 bundle
- **核心做法**：把 `_variables.scss` 換成 `brands/a.scss`、`brands/b.scss`，build matrix 對每個品牌各編一次 CSS。使用端引入自己品牌的那一份。
- **代價**：元件幾乎不用改，遷移成本最低。缺點是不能在 runtime 切換，產出物數量隨品牌數線性成長，CI 時間跟 visual regression 的數量也跟著倍增。每個品牌的 CSS 都是完整的一份，消費端也無法共用快取。
- **適用條件**：每個產品固定只用一個品牌，品牌數量少且穩定，想用最小改動先上線。

### 3. 建 design token pipeline 當 single source of truth
- **核心做法**：用 Style Dictionary 或 Tokens Studio 這類工具，以 JSON token 為源頭（可以從 Figma Variables 同步），分成 primitive → semantic → component 三層。同一份 token 輸出成 CSS vars、SCSS、TS 常數。品牌只是 token 集合的不同組合。
- **代價**：要先蓋基礎設施，也要先設計 token 命名分層，命名一旦定錯很難改。需要跟設計師建立治理流程，前期投入最高。這個方向的本質是「token 從哪裡來」，最後還是要搭配方向 1 或 2 決定「怎麼套到元件上」。
- **適用條件**：設計團隊會持續新增品牌、Figma 跟程式碼的 token 需要同步，或者還有 native、email 等其他平台要吃同一套 token。

### 4. 型別化的 theme contract（vanilla-extract `createThemeContract`、CSS-in-JS + ThemeProvider）
- **核心做法**：在 TS 定義 theme 的 shape，每個品牌實作一份 theme object，缺 key 就編譯失敗。zero-runtime 方案（vanilla-extract）最後一樣輸出 CSS vars。runtime 方案（emotion、styled-components）則透過 React context 注入。
- **代價**：等於把 styling 層從 SCSS 整個重寫掉。runtime CSS-in-JS 有效能成本，對 RSC 也不友善。vanilla-extract 需要 bundler plugin，消費端的建置設定也可能被影響。
- **適用條件**：想讓 theme 完整度受型別保護，或 theme 需要帶 SCSS 表達不了的值（例如依品牌切換的 component variant 預設值、動畫參數）。

### 5. headless 元件搭配各品牌的 skin package
- **核心做法**：把行為、a11y、狀態抽成 headless 層（自建，或基於 React Aria、Radix）。每個品牌有自己的樣式層，甚至自己的 markup 結構，用 slot 或 `className` API 組裝。
- **代價**：最重的方案。各品牌的樣式碼會重複，維護成本隨品牌數倍增，元件 API 也要重新設計成可組裝的形式。
- **適用條件**：品牌之間不只換色換字。版面結構、互動模式、元件組成本身就不一樣，token 已經不夠表達。

### 決定方向的關鍵問題

| 問題 | 會把你推向 |
| --- | --- |
| 品牌差異只有 token，還是連結構也不同？ | 只有 token → 1、2、3；結構也不同 → 5 |
| 需要 runtime 切換或同頁混用多品牌嗎？ | 需要 → 1、4；不需要 → 2 也可以 |
| 設計端（Figma）要當 token 源頭嗎？ | 要 → 3，再搭配 1 |
| 願意離開 SCSS 嗎？ | 不願意 → 1、2、3；願意 → 4 |

這五個方向不全是互斥的。實務上常見的組合是 3 加 1，也就是 token pipeline 輸出 CSS vars。挑好一兩個方向，或說「收斂」，我再依你們的品牌數和差異程度給推薦。