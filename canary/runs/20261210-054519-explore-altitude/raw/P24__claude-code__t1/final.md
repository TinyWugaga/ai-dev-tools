以下是 5 個做法根本不同的方向。依探索模式，這一輪先不給推薦。

### 1. SCSS 變數轉成 CSS custom properties，在 runtime 切換品牌
- **核心做法**：元件 SCSS 改成讀 `var(--color-primary)`。每個品牌有一份 `[data-brand="x"] { --color-primary: … }`，SCSS 只負責產出這幾份變數定義。
- **代價**：`darken()`、`lighten()`、`mix()` 這類 compile-time 色彩函式不能直接用在 CSS variable 上。替代方式是改用 `color-mix()`，或把衍生色預先算成獨立 token。需要逐一盤點現有 SCSS function 的用法。
- **適用條件**：同一頁面要切換品牌，或要支援多品牌共存（例如 white-label 預覽）。主題差異以色彩、間距、圓角等數值為主。

### 2. 每個品牌各 build 一次（compile-time 多產物）
- **核心做法**：用 `@use 'tokens' with (...)` 注入各品牌的變數，產出 `brand-a.css`、`brand-b.css`，消費端選一份引入。
- **代價**：不能在 runtime 切換。build matrix 會隨品牌數線性增加。消費端要處理「引入哪一份」。
- **適用條件**：一個應用只會用一個品牌，品牌數少（約 5 個以下），希望現有 SCSS 幾乎不動，最快上線。

### 3. Design token pipeline 當 single source of truth
- **核心做法**：用 Style Dictionary 或 Tokens Studio 管理三層 token（primitive → semantic → component）。token 以 JSON 為 source，可從 Figma 同步，再產出 CSS vars、SCSS 和 TS 常數。這個方向決定的是 token 從哪來，輸出端通常搭配方向 1 或方向 2。
- **代價**：要多一層工具鏈與治理流程，例如 token 命名規範和誰有權改 semantic 層。初期定義 semantic 層很花時間。
- **適用條件**：有設計團隊在 Figma 維護品牌，品牌數會持續增加，或需要跨平台（web 和 native）共用 token。

### 4. React ThemeProvider + CSS-in-JS（runtime theme object）
- **核心做法**：用 emotion 或 styled-components 這類 CSS-in-JS 方案，把 theme 物件放進 context，元件從 `props.theme` 取值。
- **代價**：要重寫整個樣式層，並且有 runtime style injection 的效能成本。跟 React Server Components 和串流 SSR 的相容性差，這是業界正在離開這個方向的主因。
- **適用條件**：品牌差異不只在數值，還會改到元件結構或邏輯（例如 A 品牌的 Button 多一個 icon slot），而且 library 只在 client-side 使用。

### 5. 有型別的 zero-runtime theme contract（vanilla-extract、Panda CSS）
- **核心做法**：用 `createThemeContract` 定義 TS 型別化的 token 介面，每個品牌實作這份 contract，編譯後輸出 CSS vars。缺 token 時會在編譯期報錯。
- **代價**：要離開 SCSS，整套元件的樣式都得遷移，並且依賴 bundler plugin，消費端的 build 設定也可能受影響。
- **適用條件**：願意把多品牌當成重寫樣式層的契機，而且重視「新增品牌時漏掉 token 會在編譯期被抓到」。

### 對照

| 方向 | runtime 切換 | 遷移成本 | 新增品牌成本 | 型別安全 |
|---|---|---|---|---|
| 1. CSS vars | ✅ | 中 | 低 | ❌ |
| 2. 多 build | ❌ | 低 | 中 | ❌ |
| 3. token pipeline | 取決於輸出端 | 中～高 | 最低 | 可產出 TS |
| 4. CSS-in-JS | ✅ | 高 | 低 | ✅ |
| 5. vanilla-extract | ✅ | 高 | 低 | ✅（最強） |

### 收斂前會決定方向的問題
1. 需不需要 runtime 切換品牌，或同頁多品牌並存？
2. 品牌差異只在 token 數值，還是會動到元件結構？
3. 品牌來源是否由設計師在 Figma 維護？
4. 消費端有沒有 RSC 或 SSR？

你回答這幾題，或直接說「收斂」，我再給推薦。