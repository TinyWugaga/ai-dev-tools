有五個根本做法不同的方向，差別在「品牌差異在哪一層、什麼時間點被決定」。工作目錄是空的，以下沒有對照你們的實際程式碼，只假設元件樣式是 SCSS 且直接引用 `$variable`。

### 1. Build-time 多份 CSS：每個品牌編譯一次
- **核心做法**：保留 SCSS 變數並加上 `!default`，每個品牌用 `@use ... with (...)` 覆寫，產出 `brand-a.css`、`brand-b.css`。
- **代價**：無法在 runtime 切換，同一頁也不能並存兩個品牌。品牌數乘上 light/dark 等模式後，產物與 CI 時間跟著倍增，新增品牌要重新發版。
- **適用條件**：一個 app 只服務一個品牌、品牌少且穩定，想要最小改動。

### 2. Runtime CSS custom properties：一份 CSS，換變數值
- **核心做法**：元件改吃 `var(--color-action-primary)` 這類語意 token，品牌只是 `[data-brand="a"]` 底下的一組值，可以套在任意子樹。
- **代價**：
  - `darken($primary, 10%)` 這類 Sass 編譯期運算會失效，要改成明確 token 或 `color-mix()`。
  - `@media` 條件不能用 `var()`，斷點無法隨品牌變動。
  - token 名稱成為公開 API，改名就是 breaking change。
- **適用條件**：需要 runtime 切換、白牌 SaaS、同頁多品牌，且品牌差異主要在顏色、圓角、字型、間距。

### 3. TypeScript theme 物件：主題是有型別的資料
- **核心做法**：以 `Theme` 型別定義契約，樣式改用 CSS-in-TS，例如 zero-runtime 的 vanilla-extract，或 runtime 的 Emotion 搭配 `ThemeProvider`。品牌漏填 token 會直接編譯失敗。
- **代價**：SCSS 幾乎要全部重寫。選 runtime 方案還要承擔執行成本，而且依賴 React context 的樣式不能直接用在 Server Components。
- **適用條件**：本來就想離開 SCSS，消費端都是 TypeScript，而且重視型別安全。

### 4. Headless 核心 + 品牌皮膚：分離行為與外觀
- **核心做法**：核心套件只管行為、狀態與 a11y，並開放 slot 或 `className`；每個品牌各有一個樣式套件。
- **代價**：每個品牌都要維護整套樣式，N 個品牌乘 M 個元件，修一個視覺 bug 可能要改 N 處。核心的 DOM 結構與 slot 也變成公開契約。
- **適用條件**：品牌之間連版型、密度、元件結構都不同，只換 token 值表達不了，而且各品牌有自己的前端人力。

### 5. Token pipeline：品牌定義移出元件庫
- **核心做法**：以平台中立的 token 檔（JSON，可由 Figma 同步）為唯一來源，用 Style Dictionary 之類的工具產出 SCSS、CSS variables、TS、iOS、Android 格式。元件庫只是其中一個消費者。
- **代價**：要先建立 token 分層（primitive → semantic → component）與跨團隊治理流程，前期看不到畫面成果。它只解決「值從哪來」，元件端仍要搭配方向 1、2 或 3。
- **適用條件**：有多個平台或多個 repo 共用品牌，或設計團隊要自己維護品牌值。

### 對照

| 方向 | runtime 切換 | 同頁多品牌 | 可表達的品牌差異 | SCSS 改動量 | 新增品牌的成本 |
|---|---|---|---|---|---|
| 1. 多份 CSS | 否 | 否 | 編譯期變數，含斷點 | 小 | 低，但要發版 |
| 2. CSS variables | 可 | 可 | token 值 | 中 | 低，可不發版 |
| 3. TS theme | 可 | 可 | token 值，加上部分樣式邏輯 | 大 | 低，通常要重新 build |
| 4. Headless | 視皮膚實作 | 視皮膚實作 | 幾乎不限 | 大 | 高 |
| 5. Token pipeline | 視搭配方向 | 視搭配方向 | token 值 | 視搭配方向 | 低 |

### 最能砍掉選項的三個問題
1. **品牌差異有多深？** 只換值，方向 4 就不必考慮；連結構都不同，方向 1、2、3 單獨用都不夠。
2. **要在 runtime 切換或同頁並存嗎？** 要的話，方向 1 出局。
3. **誰新增品牌？** 如果是客戶或設計師自助，不能每次都等發版，會偏向方向 2 或 5。

你可以挑一兩個方向深入，或回答這三題後說「收斂」，我再給推薦。