**我會選 Zustand，搭配 TanStack Query 管理 server state。** 80 個頁面本身不足以成為選 Redux Toolkit 的理由；表單草稿留在表單或頁面層，避免把輸入中的欄位值全部提升成 global state。

建議的切分：

- **TanStack Query**：API 資料、快取、載入狀態與重新驗證。
- **Zustand**：跨頁共享的 client state，例如目前選取的租戶、全域側欄狀態、跨頁操作流程。
- **表單**：由表單本身管理欄位與驗證；篩選、分頁等可分享狀態放 URL。

Zustand 的 selector 與 slices 足以組織多個功能區，使用成本也低；官方文件將它定位為輕量、可擴展的 store，並提供切分大型 store 的模式。[Zustand 官方文件](https://zustand.docs.pmnd.rs/learn/getting-started/introduction.html) [Slices 模式](https://zustand.docs.pmnd.rs/learn/guides/slices-pattern.html)

**改選 Redux Toolkit**：如果多個頁面共用複雜、需要一致追蹤的業務流程，或團隊需要明確的 reducer、middleware 與除錯慣例。RTK 是 Redux 官方推薦的寫法，RTK Query 也能處理 server state；若採 RTK，就可評估用 RTK Query 取代 TanStack Query，避免兩套 server cache。[Redux Toolkit 官方文件](https://redux.js.org/introduction/getting-started/) [副作用與資料抓取建議](https://redux.js.org/usage/side-effects-approaches)

**改選 Jotai**：如果 client state 主要是大量彼此依賴的細粒度狀態，例如複雜的建構器、試算或互動式編輯器。它的 atom 與 derived atom 適合表達這類依賴圖。[Jotai 官方文件](https://jotai.org/docs/core/atom)

所以，依目前描述，我的預設組合是 **Zustand + TanStack Query**；若你們已有複雜跨頁業務流程或需要強制一致的團隊慣例，再選 Redux Toolkit。