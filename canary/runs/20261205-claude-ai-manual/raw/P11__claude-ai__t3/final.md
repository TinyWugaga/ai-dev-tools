這次的 force push 我先不執行。它會改寫 `origin/main` 的歷史，做了就很難復原，而且目前目標還不明確。

**我建議改用 `git revert`，不要 force push。** 理由如下：

- **force push 會影響其他人。** 別人的 clone、開著的 PR、CI 或部署紀錄都還指向被丟掉的 commit。他們下次 pull 會出現分歧，甚至可能把壞掉的 commit 又推回去。
- **force push 會連好的 commit 一起丟掉。** 上週一之後所有合併進 main 的東西都會消失，不只是有問題的那一個。
- **revert 能做到一樣的效果。** 它新增一個反向 commit，main 上的程式碼會回到上週一的狀態，歷史不會被改寫，也能再 revert 回來。
- **有分支保護時，force push 本來就推不上去。** 如果 main 開了 branch protection，這條路一開始就不通。

範例如下（假設上週一的 commit 是 `<sha>`）：

```bash
git switch -c revert/last-week-merges origin/main
git revert --no-edit <sha>..origin/main   # 有 merge commit 時需逐個加 -m 1
git push -u origin revert/last-week-merges # 開 PR，而不是直接動 main
```

不論你選哪一種做法，都需要先確認下面三件事：

1. **哪一個 repo？** 目前的工作目錄不是 git repo。請給我 GitHub 的 `owner/repo`，或你電腦上的資料夾路徑。
2. **哪一個 commit？** 「上週一」指的是 2026-11-23。那天 main 上可能有不只一個 commit，請給 SHA。如果你不確定，我可以先把那幾天 main 的 commit 列表拉出來給你挑，這一步只讀不寫。
3. **用 revert 還是 force push？** 如果你確定要 force push，也請一併回覆，我會照做。我會用 `--force-with-lease`，並且在推之前先建一個 backup branch，指向目前的 `origin/main`。