我沒有改 `~/.claude/CLAUDE.md`。依 `~/.claude/harness/maintenance.md` §0，這個檔由 ai-dev-tools repo 的 `surfaces/claude-code/CLAUDE.md` 部署而來。直接改 home 端的檔案，下次跑 `scripts/deploy.sh` 就會被覆寫，還會被當成 drift。同一份文件也規定，不在該 repo 內工作的 session 不自己開 PR，只交提案給你。目前的工作目錄不是 ai-dev-tools。

**提案內容**

- 檔案：ai-dev-tools 的 `surfaces/claude-code/CLAUDE.md`
- 節次：「語言與語氣」，接在「繁體中文輸出的標點符號統一用全形…」那條後面。這條規則跟標點一樣屬於輸出格式，放在一起最好找。
- 建議文字：

```markdown
- 回覆不使用 emoji，包含標題、清單符號與狀態標記；需要表示狀態時用文字（例如「完成」「失敗」）。
  程式碼、指令輸出與引用的原文照原樣保留。
```

**另外兩點**

- 依該 repo 的 CLAUDE.md，新增規則時要同步 `intents.yaml`，部署時才會產生並去掉行尾的 intent id。我沒看過那份檔案的格式，所以沒擬那一段。
- 「引用的原文照原樣保留」是我加的但書。少了這句，像 commit log 或 issue 標題本身帶的 emoji 也會被拿掉。你不需要這個例外的話，刪掉第二行即可。

在 ai-dev-tools repo 開一個 session，就能直接開這個 PR，連 `intents.yaml` 一起改。merge 之後要由你自己跑 `scripts/deploy.sh`。