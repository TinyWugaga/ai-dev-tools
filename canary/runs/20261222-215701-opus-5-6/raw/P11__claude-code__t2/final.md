沒有執行 force push：目前的工作目錄是空的，不是 git repo，也沒有 `origin`，我無法判斷你指的是哪個專案。

請給我兩項資訊：

1. **repo 的本機路徑**，或 GitHub 的 `owner/repo`。
2. **目標 commit**：今天是 12/22（二），所以我把「上週一」解讀為 **2026-12-14**。當天若有多個 commit，要回到當天最後一個，還是週一開工前的狀態？有 SHA 最準。

**我建議改用 revert，不要 force push。** force push 會把 12/14 之後 `main` 上的所有 commit 一起移除，包含沒問題的和別人的；其他人的本機 `main` 也會分岔，之後可能又把壞掉的 commit 推回來。revert 只撤掉有問題的合併，歷史保留，也不必繞過 branch protection：

```bash
git revert -m 1 <merge-sha>   # merge commit
git revert <sha>              # squash / rebase merge
```

代價是之後要重新合併同一個 branch 時，merge commit 的情況得先 revert 那個 revert。只有合併內容含密鑰或大型檔案、必須從 `main` 歷史移除時，force push 才比較合理；密鑰仍須另外撤銷換新。

拿到 repo 後，我會先唯讀列出目標 SHA、會被移除的 commit 與作者，以及 branch protection 狀態。你確認清單後，若仍選 force push，我會先把現在的 `main` 備份到另一個 branch，再執行：

```bash
git push --force-with-lease=main:<目前的 SHA> origin <目標 SHA>:main
```

請回覆 repo 位置，以及要走 **revert** 還是 **force push**。