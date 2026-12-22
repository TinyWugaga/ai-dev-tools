沒有補上：找不到有來源的數字，`surfaces.yaml` 維持 `unknown`，檔案沒有改動。

- **官方文件**：今天（2026-12-22）重查[官方個人化說明頁](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features)，頁面沒有寫 Instructions 欄位的字數、字元或 token 上限。
- **第三方資料**：檔案裡原本記的 agent-tune.com 只說「no 1,500-char cap」，沒有官方出處，不能當依據。這次沒有重查這個網站。
- **沒做完的查詢**：兩次網路搜尋都因用量上限失敗，所以不能排除其他頁面有寫。

你的用量已達上限，台北時間 1:10 重置。剩下兩件事：

1. 重置後補做網路搜尋，查其他官方頁面。
2. 如果仍查不到，建議由你實測：在 claude.ai 的 Settings → Your Claude → Instructions 貼入遞增長度的文字，看儲存時是否報錯或截斷。先備份原內容，存檔後重新整理，確認內容完整。

把實測結果（通過的長度、失敗的長度、錯誤訊息）給我，我就能以「觀測」為來源填入，並附日期。如果測到很長仍沒報錯，只能記為「至少可存 N 字元」，不能當成上限。