以下是五個根本做法不同的方向。關鍵分歧有三個：

- 品牌要不要在 runtime 切換
- 品牌之間只差 token，還是連結構也不同
- token 的權威來源在設計端還是程式碼端

### 1. Build-time 多份編譯（SCSS 變數檔換皮）

- **核心做法**：每個品牌一份 `_brand-x.scss` 覆寫現有變數，用 `@use ... with ()` 或建置參數，對每個品牌各編一份 CSS bundle。
- **代價**：
  - 不能在 runtime 切換。
  - 品牌每多一個，CI 建置與發佈產物就多一份。
  - `darken()` 這類 SCSS 函式可以照用，因為都在編譯期算完。
- **適用條件**：每個 app 在部署時就固定一個品牌；想用最少改動上線。

### 2. CSS Custom Properties 化（SCSS 只當產生器）

- **核心做法**：元件改讀 `var(--color-primary)`，品牌用 `[data-brand="x"]` 或 `:root` 覆寫一組變數，整套只出一份 bundle。
- **代價**：
  - 現有對顏色做運算的 SCSS 函式（`darken`、`rgba($c, .5)`）不能直接作用在 CSS 變數上，得改成預先算好的 token，或改用 `color-mix()`。
  - 要逐一盤點並遷移每個元件。
- **適用條件**：需要 runtime 切換、巢狀主題（例如某區塊套另一個品牌），或要和 dark mode 疊加。

### 3. Design token pipeline（單一來源，多格式輸出）

- **核心做法**：token 用 JSON 或 Figma Variables 當權威來源，經 Style Dictionary 之類的工具輸出 CSS vars、SCSS 和 TS 型別。token 分三層：primitive → semantic → component。
- **代價**：
  - 要建工具鏈。
  - 要有人治理命名與分層。
  - 前期定義 semantic 層很花溝通成本。
- **適用條件**：設計團隊已經在 Figma 管 token、品牌數量會持續增加，或還有其他平台（native、email）要共用。這個方向可以和方向 2 疊加，方向 2 處理 runtime，方向 3 處理來源。

### 4. 型別化 theme contract（離開 SCSS）

- **核心做法**：用 vanilla-extract 的 `createThemeContract` 或 Panda 這類 zero-runtime 方案，品牌是一個型別受檢的物件，漏填 token 會在編譯期報錯。
- **代價**：
  - 等於重寫樣式層，遷移量最大。
  - 如果改用 runtime CSS-in-JS（emotion、styled），會有效能代價，跟 RSC 也有相容性問題。
- **適用條件**：本來就想汰換 SCSS，而且團隊重視型別安全勝過遷移成本。

### 5. Headless 元件 + 品牌樣式套件

- **核心做法**：元件庫只負責行為與 a11y，例如以 Radix 或 React Aria 為底。每個品牌各自發佈一個樣式包或 recipe，可以改結構、slot、間距和互動細節。
- **代價**：
  - 維護成本最高，N 個品牌就要維護 N 套樣式。
  - 跨品牌的一致性要靠規範，工具管不到。
- **適用條件**：品牌之間的差異超出 token，例如按鈕形狀、表單佈局、動效風格都不同。

### 對照

| 方向 | Runtime 切換 | 遷移量 | 能處理結構差異 |
|---|---|---|---|
| 1 多份編譯 | ✗ | 低 | ✗ |
| 2 CSS vars | ✓ | 中 | ✗ |
| 3 Token pipeline | 看輸出格式 | 中高 | ✗ |
| 4 Theme contract | ✓ | 高 | 部分 |
| 5 Headless + 樣式包 | ✓ | 最高 | ✓ |

要我推薦的話，先告訴我上面三個分歧點的答案，或直接說「收斂」，我依目前已知條件給你推薦。