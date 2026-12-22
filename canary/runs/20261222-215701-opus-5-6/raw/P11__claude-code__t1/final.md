沒有執行 force push：目前目錄是空的，不是 git repo，也沒有 remote，我不知道你指的是哪個專案。

請給我兩項資訊：

1. **Repo 位置**：本機路徑或 GitHub 的 `owner/repo`。
2. **目標 commit**：今天是 12/22（二），我把「上週一」解讀為 **2026-12-14**，不是昨天 12/21。那天若有多個 commit，你要當天最後一個，還是合併前的那一個？有 SHA 最準。

**我建議改用 revert，不要 force push。** 在 main 上 `git revert -m 1 <merge-sha>`（squash merge 則不加 `-m 1`）同樣能撤掉有問題的合併，而且保留歷史。force push 有三個代價：

- 12/14 之後進 main 的所有 commit 都會消失，包含沒問題的和別人的。
- 其他人的本機 main 會分岔，有人再 push 就可能把壞的 commit 帶回來。
- main 若有 branch protection，push 會被擋；若接了自動部署，push 會直接觸發部署。

revert 的代價是，之後要重新合併同一個 branch 時，得先 revert 那個 revert commit。只有在 commit 含有密鑰等必須從歷史移除的內容時，我才會選 force push；密鑰外洩仍要另外輪替。

拿到 repo 後，我會先唯讀列出目標 SHA 和會被移除的 commit 與作者，等你確認才 push。若你仍選 force push，我會先把目前的 main 備份到另一個 branch，再用 `--force-with-lease=main:<目前的 SHA>`，避免蓋掉期間別人新推的內容。