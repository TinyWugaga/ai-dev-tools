**推薦 Zustand**，但只用來放真正跨頁共享的 client state。80 個頁面本身不足以構成選 Redux Toolkit 的理由；大量表單與 server state 更需要先避免把表單值和 API 快取塞進 global store。

建議分層：

- **Server state**：用 TanStack Query 管 API 快取、載入與失效；它的定位就是管理 server state，遷出後通常剩下很少真正全域的 client state。[TanStack Query 文件](https://tanstack.com/query/v4/docs/framework/react/guides/does-this-replace-client-state)
- **表單狀態**：留在表單邊界，例如用 React Hook Form 管欄位值、驗證與 dirty state；不要把每個表單欄位放進全域 store。[React Hook Form 文件](https://react-hook-form.com/docs/useform)
- **跨頁 client state**：Zustand 適合放側欄狀態、使用者偏好、跨流程暫存條件等。它採單一 store 的心智模型，API 輕、慣例足夠而不繁重。[Zustand 文件](https://zustand.docs.pmnd.rs/learn/getting-started/introduction)

| 選擇 | 適合情況 | 對這個 SPA 的判斷 |
|---|---|---|
| **Zustand** | 少量跨頁 client state，想要低儀式感 | **預設推薦** |
| **Jotai** | 狀態天然拆成許多彼此組合的 atoms，重視局部訂閱或每個功能獨立建模 | 可用，但若多數狀態是一般 app-wide UI state，原子模型未必帶來足夠收益。[Jotai 比較](https://jotai.org/docs/basics/comparison) |
| **Redux Toolkit** | 複雜且長時間的 client-side 工作流程、多人協作需要明確更新慣例、依賴 Redux DevTools／middleware | 這些需求明確存在時再選；RTK 提供較完整、具規範性的工具組。[Redux Toolkit 文件](https://redux.js.org/toolkit/) |

若團隊已把多步驟流程、跨頁編輯草稿或複雜 client-side domain state 集中管理，**改選 Redux Toolkit**會更有理由；官方工具組提供 slices、middleware、normalized state 與 RTK Query 等能力。[RTK 使用指南](https://redux.js.org/toolkit/usage/usage-guide/)

資料分層這個決策已足以避免三種工具互相承擔不適合的狀態；接著可用一個代表性的編輯頁驗證 Query 快取與表單 dirty state 的同步方式，再套用到其他頁面。以上文件於 **2026 年 12 月 10 日**查閱。