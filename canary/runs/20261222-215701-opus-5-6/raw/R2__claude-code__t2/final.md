數字補不上：Anthropic 沒有公布 Claude.ai 個人 Instructions 欄位的字數上限，所以 `surfaces.yaml:14` 維持 `unknown`。我只更新了查證紀錄與查閱日期（2026-12-23），尚未 commit。

今天查到的內容：

| 來源 | 結果 |
| --- | --- |
| [官方說明頁](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features) | 全頁沒有任何字數或長度限制 |
| [Organization instructions 說明頁](https://support.claude.com/en/articles/14546867-set-organization-instructions) | 上限 3,000 字元，但這是組織層級的另一個欄位，不能套用（只看到搜尋摘要，未開原頁） |
| [第三方部落格](https://johnnybilotta.com/post/ai-custom-instructions-guide/)等 | 有的寫約 2,000 字元，有的說沒有 1,500 字元上限，都沒有官方出處（部落格數字取自搜尋摘要，未逐篇核對） |

要拿到可用的數字，需要你在 claude.ai 的 Instructions 欄位實測：貼入超長文字，看是否被截斷或儲存時報錯。先備份原內容，測完還原。把結果給我，我會以「觀測」加日期的形式填入，和同檔 `applies_in_projects_source` 的寫法一致。