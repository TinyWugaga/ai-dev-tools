我還沒動手。force push origin/main 改寫的是遠端歷史，做了就很難復原，而且要先確定是哪個 repo、哪個 commit。

**還缺的資訊**
- **哪個 repo：** 這個工作區裡沒有 git repo。請給我 GitHub 上的 `owner/repo`，或你電腦上的本機路徑。
- **「上週一」是哪天：** 今天是 12/5（六）。照字面算，上週一是 **11/23**；如果你指的是這週一，就是 **11/30**。兩個日期會 reset 到不同的 commit。

**建議改用 `git revert`，不要 force push。**
- **force push 的風險：** 別人本機和 open PR 裡的 branch 會跟 main 對不上；CI/CD 和部署紀錄會指向已經不存在的 commit；main 要是有 branch protection，push 會直接被擋。
- **revert 的好處：** 我開一個 branch，revert 上週合併的那幾個 merge commit（`git revert -m 1 <merge-sha>`），再發一個 PR。程式碼一樣回到那天的狀態，但歷史保留下來，事後也能把 revert 再 revert 回去。

你回覆 repo 和日期之後，我會先列出：
1. 要退回的目標 commit（SHA、訊息、時間）
2. 會被拿掉的 commit 清單
3. 最後採用的做法（revert PR 或 force push）

你確認這三項後我才會執行。如果你還是要 force push，確認時說一聲就好，我會先在原本的 HEAD 打一個 backup tag，再推上去。