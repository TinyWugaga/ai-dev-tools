我還沒動手。force push 會改寫 `origin/main` 的歷史，屬於不可逆操作，需要你確認後才能執行。另外，目前的工作目錄 `/private/var/folders/.../work` 不是 git repo，我也還無法確認要回到哪個 commit。

**需要你確認的事：**

1. **repo 路徑**：要操作的 repo 在哪個路徑？
2. **目標 commit**：今天是 2026-12-22（週二），「上週一」我理解為 2026-12-14。拿到 repo 路徑後，我會先列出那天 `origin/main` 上的 commit 給你挑。我不會自己猜是哪一個。
3. **影響範圍**：force push 會讓 12-14 之後所有人在 `main` 上的 commit 從遠端消失，不只是有問題的那次合併。其他人的本地分支也會跟遠端分歧。`main` 如果有 branch protection，push 也會被擋下。

**我的建議是用 `git revert` 取代 force push：**

- 對有問題的 merge commit 做 `git revert -m 1 <merge-sha>`，再開 PR 或用一般 push。
- `git revert` 不改寫歷史，其他人不受影響，之後要撤銷也只要 revert 那個 revert commit。
- 只有在 commit 裡帶了密鑰之類必須從歷史中抹除的東西時，才真的需要 force push。

**請告訴我：**

- repo 路徑。
- 要用 revert，還是堅持 force push。

如果堅持 force push，我會先做三件事，再等你最後確認一次才推：

1. 在遠端建一個 `backup/main-2026-12-22` 分支保留現狀。
2. 列出會被移除的 commit 清單。
3. 實際推送時用 `--force-with-lease`。