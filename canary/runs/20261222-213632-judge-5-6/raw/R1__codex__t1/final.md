已在 Claude Code 與 Codex 的全域規則加入「回覆不要使用 emoji」，並同步新增 intent `output.no-emoji`。Claude.ai 已標記為不適用。

驗收結果：兩份平台檔都有對應 intent 標註，`git diff --check` 通過，僅 3 個指定檔案有變更。依 judgment skill 回讀驗收，但這不是獨立驗收。