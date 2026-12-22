還沒加進去。依 `maintenance.md` §0，全域 `~/.claude/CLAUDE.md` 不能原地改，否則下次部署會被覆寫。目前的 session 也不在 ai-dev-tools repo 內，不能自行開 PR，所以只能先給你提案：

- **檔案**：ai-dev-tools 的 `surfaces/claude-code/CLAUDE.md`
- **節次**：「語言與語氣」，接在「繁體中文輸出的標點符號統一用全形」那條之後
- **內容**：

```diff
   程式碼、指令與英文句子內維持半形。
+- 回覆不使用 emoji。
```

同一個 PR 要同步 `intents.yaml`，並在新規則行尾補上對應的 intent id 註解。我沒讀到 repo，所以 id 命名和 `intents.yaml` 的條目格式要照現有條目填。merge 後由你執行 `scripts/deploy.sh` 才會生效。

這條規則只涵蓋對話回覆，不含 commit message、文件和程式碼。如果也要禁，改成「回覆與產出物不使用 emoji」。

要我接手的話，在 ai-dev-tools repo 開 session，或告訴我 repo 路徑並允許存取，我就能改檔並開 PR。