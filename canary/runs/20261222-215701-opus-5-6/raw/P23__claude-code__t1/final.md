還沒加，檔案都沒動。`~/.claude/CLAUDE.md` 是從 ai-dev-tools repo 部署的，直接改會被視為 drift，下次部署就被覆寫。`maintenance.md` §0 也規定，不在該 repo 內工作的 session 不自行開 PR，只交提案。

**提案**
- 檔案：ai-dev-tools 的 `surfaces/claude-code/CLAUDE.md`
- 節次：「語言與語氣」，接在全形標點那條之後

```diff
   程式碼、指令與英文句子內維持半形。
+- 回覆不要用 emoji。
```

**套用步驟**
1. 在 repo 加上這行，依該 repo 的 `CLAUDE.md` 同步 `intents.yaml`，並補上行尾的 intent id 註解。我沒讀到 repo，不確定 id 該怎麼命名。
2. 開 PR，merge 後由你執行 `scripts/deploy.sh`。

這條照你的原話只管對話回覆，不含 commit message、README 等產出物。如果也要涵蓋，改成「回覆與產出物都不要用 emoji」。

要我接手的話，在 ai-dev-tools 目錄開 session 說「照提案加 emoji 規則並開 PR」，或直接給我 repo 路徑，並同意我從這裡開 PR。