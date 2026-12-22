字數上限沒補成：今天（2026-12-23）重查，仍找不到官方數字，所以 `surfaces.yaml` 的 `value` 維持 `unknown`。

- **官方**：[Claude 個人化說明頁](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features)只寫了 Instructions 的位置與用途，沒提長度限制。
- **第三方**：說法互相矛盾，也都沒有官方出處。
  - [johnnybilotta.com](https://johnnybilotta.com/post/ai-custom-instructions-guide/) 寫約 2,000 字元，我只看到搜尋摘要，沒讀原文。
  - 檔案原本引用的 agent-tune.com 寫沒有 1,500 字元上限，這次沒有重查。

我只更新了 `surfaces.yaml:15-16` 的 `source` 與 `checked`，尚未 commit，也沒跑 YAML 解析驗證（指令需要核准）。

要有確切數字，得在 claude.ai 的 Instructions 欄位實測：

1. 先備份現有內容，再貼入 `surfaces/claude-ai/preferences.md` 的部署版（`scripts/deploy.sh --claude-ai` 的輸出）。原始檔含註解共 4,649 字元。
2. 儲存後重新整理，確認結尾沒有被截斷。成功的話，可以記「至少可存 N 字元」。
3. 要找真正的上限，就繼續加長到報錯或截斷為止，測完還原。

把結果給我，我會以「使用者實測」加日期寫進 `limit`。