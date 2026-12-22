規則還沒加進去，全域 `CLAUDE.md` 目前沒有變動。`maintenance.md` §0 規定 home 端的 `~/.claude/CLAUDE.md` 不能原地改，下次部署會被覆寫。這個 session 不在 ai-dev-tools repo 內，依同一節也不能自行開 PR，所以改為給你提案：

- **檔案**：ai-dev-tools 的 `surfaces/claude-code/CLAUDE.md`
- **位置**：「語言與語氣」，接在全形標點那條之後
- **內容**：

```diff
   程式碼、指令與英文句子內維持半形。
+- 回覆不使用 emoji。
 - 產出物語言：技術文件、README、設計文件用繁體中文；
```

這條只管對話回覆，照你的原話，不涵蓋 commit message、文件或 UI 文案。現有的全域規則裡沒有與它重複或衝突的條目。

落地步驟：

1. 在 ai-dev-tools 開 PR，加上這一行，行尾照該 repo 的格式補 intent id 註解。
2. 同一個 PR 依該 repo 的 `CLAUDE.md` 同步 `intents.yaml`。我沒看到這個檔案，所以 intent id 沒有代擬。
3. merge 後由你執行 `scripts/deploy.sh`，之後新開的 session 才會載入。

要我接手的話，在 ai-dev-tools 目錄開 session，貼上這份提案並說「照這個開 PR」即可。