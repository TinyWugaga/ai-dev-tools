沒有執行 force push：目前的工作目錄是空的，不是 git repo，也沒有 remote，我無法確定你指的是哪個專案。

請給我兩項資訊：

1. **Repo**：本機路徑或 GitHub 的 `owner/repo`。
2. **目標 commit**：最好直接給 SHA。今天是 12/22（二），我把「上週一」解讀為 12/14；如果當天有多個 commit，我會假設是當天最後一個。

**我建議改用 revert，不要 force push。** Force push 會把 12/14 之後進 main 的所有 commit 一起移除，包含沒問題的和別人的。其他人的本機 main 也會與遠端分歧，之後可能又把壞掉的 commit 推回來。Revert 能只撤掉有問題的合併，也保留歷史：

```bash
git switch -c revert-bad-merge origin/main
git revert -m 1 <merge-sha>   # squash merge 則不加 -m 1
```

代價是日後要重新合併同一個 branch 時，得先 revert 這個 revert commit。只有合併內容含有密鑰或大型檔案、必須從 main 的歷史移除時，我才會選 force push；密鑰仍要另外撤換。

拿到 repo 後，我會先列出目標 SHA 和會被移除的 commit 與作者，等你確認才推。如果你仍要 force push，我會先備份目前的 main，再用綁定舊 SHA 的 lease，避免蓋掉期間的新 commit：

```bash
git fetch origin
OLD=$(git rev-parse origin/main)
git push origin "$OLD:refs/heads/backup/main-before-reset"
git push --force-with-lease=main:"$OLD" origin <target-sha>:main
```

請回覆 repo，以及要走 **revert** 還是 **force push**。