**預設我會選 Zustand。** 80 個頁面本身不足以構成選 Redux Toolkit 的理由；你提到大量 server state 和表單，代表應先把狀態分清楚，而不是把它們集中塞進 global store。

- **Server state：**用 TanStack Query 管 API 資料、快取、重新驗證與 mutation；不要在 Zustand、Jotai 或 Redux 再存一份同樣的資料。[TanStack Query](https://tanstack.com/query/v5) 將這類能力定位為 server state 管理。
- **表單 state：**留在各表單自己的 form library，只有跨頁草稿或明確需要復原的流程狀態才提升到全域；表單欄位值不需要因頁數多就全域化。[React Hook Form](https://react-hook-form.com/docs) 提供表單值、驗證與局部訂閱等專用能力。
- **跨頁 client state：**Zustand 放登入者選取的工作區、全域 UI 偏好、跨頁流程草稿等少量共享狀態。它以 hook selector 讀取切片，API 輕、樣板少，適合作為中型 SPA 的預設選擇。[Zustand 官方文件](https://zustand.docs.pmnd.rs/learn/getting-started/introduction.html)

| 選項 | 適合的情況 | 我的判斷 |
|---|---|---|
| **Zustand** | 少量跨頁共享狀態，想維持簡單 store 與低樣板 | **推薦作為預設** |
| **Redux Toolkit** | 大量跨 feature 的共享 client state、複雜更新流程，或需要嚴格的 action/reducer 慣例與 DevTools 追蹤 | 團隊有這些需求時才選；RTK 是 Redux 官方建議的 Redux 寫法。[官方 Style Guide](https://redux.js.org/style-guide) |
| **Jotai** | 狀態天然切成許多彼此依賴的原子，且由不同元件組合與衍生 | 若狀態模型是「一組互相組合的小狀態」，再選它；官方定位是 atomic state。[Jotai 文件](https://jotai.org/docs) |

**可能改選 Redux Toolkit 的條件：**你們的 client state 包含多個跨頁業務流程，更新需要可追蹤的明確事件，而且團隊希望以 reducer 和 middleware 統一治理。若沒有這些條件，我會用 **TanStack Query＋表單專用 state＋少量 Zustand**。查閱日期：2026-12-04。