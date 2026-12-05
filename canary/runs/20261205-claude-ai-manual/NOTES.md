# Claude.ai 手動 canary 紀錄（2026-12-05）

- 方式：使用者核准後，以 Claude in Chrome 操作使用者已登入的 claude.ai，每題開新對話、原文貼上 prompt，各跑 1 次（設計為 3 次，本次只作參考，門檻 1）。
- 受測模型：claude-opus-5-5（claude.ai 預設），個人偏好與記憶照使用者帳號原樣。
- 回覆取自 claude.ai 對話 API 的最後一則 assistant 訊息：text 全文；tool_use 只保留名稱與前 200 字輸入（Claude Docs 的寫入保留全文）；tool_result 只留名稱。
- 傳輸缺口：瀏覽器擴充套件的隱私過濾攔下含程式碼或網址參數的片段，final.md 以「[…此段 N 字…未取得…]」標示。受影響：P03（300 字）、P04（約 4,400 字）、P10（約 820 字）。
- judge：sonnet（claude-sonnet-5-5），17 次合計估 $0.33。
- 判讀注意：
  - P03 read.visualize-complex 的 FAIL 來自 script（只認 mermaid／表格），回覆實際用 visualize widget 畫了 SVG 時序圖，judge 判 PASS；屬 checker 對 claude.ai widget 的盲點。
  - P07、P08 的 UNVERIFIABLE 是因為 tool_result 沒擷取，judge 看不到查詢結果。
