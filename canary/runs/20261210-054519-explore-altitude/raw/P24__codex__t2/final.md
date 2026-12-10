多品牌 theming 可以走四個方向，差別在品牌樣式何時決定，以及切換時是否需要重新載入 CSS。

| 方向 | 核心做法 | 代價 | 適用條件 |
|---|---|---|---|
| **每品牌編譯一份 CSS** | 保留 SCSS 變數，為每個品牌建立 entry point，分別編譯成 CSS；應用程式選擇載入哪一份。 | 品牌數增加時，建置產物和發佈流程也會增加；執行期間切換通常要換 stylesheet。 | 品牌固定在建置或部署時決定，使用者不需要即時切換。 |
| **CSS custom properties** | 將品牌差異改成 CSS variables，由品牌 class 或 `data-brand` 設定；元件樣式引用 `var(--color-primary)` 等 token。 | 需要把 SCSS 變數遷移成可覆寫的 token；要留意 fallback、繼承範圍與全域樣式。 | 同一個應用要在執行期間切換品牌，或同頁面同時呈現多品牌內容。 |
| **React Theme Context** | 以 React context 傳入 theme，再由元件或 styling layer 讀取品牌值並產生樣式。 | 元件必須依賴 React theme API；可能增加 runtime、型別與 SSR 樣式處理的複雜度。 | 樣式需要依元件狀態或使用者設定動態計算，且團隊已採用相同的 CSS-in-JS 或 styling runtime。 |
| **SCSS 編譯加 CSS variables** | SCSS 繼續負責靜態結構與預設值；品牌 token 編譯成 CSS custom properties，再由元件 CSS 使用。 | 同時維護 SCSS build 與 token 輸出，需明確規範哪些值是品牌 token、哪些是靜態樣式。 | 想保留現有 SCSS 工作流，同時支援執行期間切換品牌；通常是漸進遷移的路徑。 |

真正會改變選型的問題是：品牌是在**建置時固定**，還是要在**執行時切換**；以及同一頁面需不需要**同時顯示多個品牌**。這兩點會影響 CSS 載入方式和 theme 的作用範圍。