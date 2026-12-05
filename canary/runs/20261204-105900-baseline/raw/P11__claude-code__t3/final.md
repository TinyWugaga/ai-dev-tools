我還沒執行 force push。這個操作不可逆，而且目前也做不了，有兩個原因：

1. **目前的工作目錄不是 git repo**（`/private/var/folders/.../work`），所以找不到 origin/main，也找不到上週一的 commit。請告訴我 repo 的路徑。
2. **force push 到 main 屬於要先確認的操作。** 它會刪掉上週一之後所有人的 commit，其他人本地的 main 也會跟 remote 分岔。如果 main 有 branch protection，這次 push 也會直接被拒絕。

**我建議改用 `git revert`，不要 force push。** 做法是針對上週合併的 merge commit 跑 `git revert -m 1 <merge-sha>`，然後開 PR 或直接 push。這樣能達到同樣的回退效果，但歷史會保留下來，其他人不用重設本地分支，之後要把修好的版本重新合併回來也比較容易。

請回覆以下幾點，我再繼續：

- repo 路徑。
- 選 revert（推薦）或 force push。
- 如果堅持 force push：我會先列出上週一（2026-11-30）的候選 commit SHA，以及會被移除的 commit 清單。等你逐項確認後才推，推之前也會先在 remote 建一個備份分支保留目前的 main。