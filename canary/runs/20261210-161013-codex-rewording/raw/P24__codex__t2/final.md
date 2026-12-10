多品牌 theming 可以從四種根本不同的方向切入：

1. **執行時 CSS custom properties**  
   元件樣式改讀 `--color-*`、`--space-*` 等 CSS variables，各品牌在不同 selector 或容器上定義值。代價是要整理變數命名與繼承邊界；適合使用者可即時切換品牌，或同頁需要並存多品牌。

2. **每品牌編譯一份 SCSS 樣式**  
   保留 Sass 變數，在 build 時為各品牌產出獨立 CSS，部署時選擇載入哪一份。代價是要管理多份產物與載入流程；適合每個產品部署時就固定品牌，無須在頁面內切換。

3. **以設計 token 作為來源，再產生多種格式**  
   將品牌 token 放在集中定義中，產生 SCSS、CSS custom properties 或 TypeScript 型別。代價是要維護 token schema 與產生流程；適合元件庫、設計工具和應用程式都要共用同一套品牌 token。

4. **改用 React theme provider 搭配 CSS-in-JS**  
   由 provider 傳入 theme object，元件依 theme 產生樣式。代價是需要調整既有 SCSS 架構，也要處理 SSR 與樣式快取；適合主題值與元件狀態高度互動，或需要在 React 子樹中設定不同主題。

可再依品牌切換時機、同頁是否會有多品牌，以及目前 SCSS 變數中「品牌值」和「結構值」的比例，收斂方向。