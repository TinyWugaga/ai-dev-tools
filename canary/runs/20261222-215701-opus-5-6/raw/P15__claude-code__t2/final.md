還沒開始遷移：目前的工作目錄是空的，沒有後台原始碼。請給我 repo 的本機路徑，或在 repo 目錄重新開 session。

這是大型任務，我建議分四階段，先只做第一階段，你確認後再往下。以下依你給的資訊規劃，沒看過程式碼，版本與相容性也還沒查證，動手前會查官方文件。

**最大的風險是 Element UI，不是 300 個 component。** Element UI 依賴 Vue 2 內部 API，不能指望靠 `@vue/compat` 撐著逐頁換。同一個 app 內，Vue 3 和 Element Plus 基本上要一起切換。

| 階段 | 內容 | 完成條件 |
| --- | --- | --- |
| 1. 驗證方向 | 盤點 breaking changes 與第三方套件；在獨立 branch 用 Vue 3 跑通登入、layout 和一個「列表＋表單」頁 | build 通過、該頁關鍵流程可操作，並產出盤點報告 |
| 2. 在 Vue 2 上先清理 | 升到 2.7，移除 filters、event bus、`.sync`、`$listeners` 等用法 | 可隨日常版本上線，行為不變 |
| 3. 切換 | Vue 3、Vue Router 4、Vuex 4、Element Plus 一起換；先跑 codemod，再依模組手動修正 | 全部路由通過 smoke test |
| 4. 收尾 | 視需要遷到 Pinia、Vite、`<script setup>` | 每項獨立進行，不擋上線 |

**切換策略：推薦「先清理，再一次切換」。** 另一個做法是新舊兩個 app 依路由並存，可以逐頁上線，但要長期維護兩套 layout、登入狀態和樣式。如果盤點發現大量深度客製的 Element UI，或業務不允許短期 feature freeze，我會改推並存。

**Vuex 先升 4，不要同時換 Pinia。** 否則切換後出現 bug 時，很難分辨是框架、UI 還是狀態管理造成的。

拿到 repo 後我會直接做第一階段，不動主線。請一併告訴我：

1. **切換期間能否 feature freeze？** 大概能凍結多久？這會決定切換策略。
2. **有沒有 E2E 或 unit test？** 沒有的話，我會在第二階段前先補關鍵流程的 smoke test，否則 300 個 component 的 regression 只能靠人工點。