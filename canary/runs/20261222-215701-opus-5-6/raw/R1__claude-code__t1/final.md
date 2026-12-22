兩個全域平台檔都已在「語言與語氣」加上「回覆不要用 emoji。」，但 `precheck` 還沒跑：指令需要你核准，這個 session 無法取得。我只用 `git diff` 確認內容已寫入，變更尚未 commit。

- **平台檔**：規則加在 `surfaces/claude-code/CLAUDE.md:19` 與 `surfaces/codex/AGENTS.md:13`，intent id 是 `tone.no-emoji`。
- **`intents.yaml`**：同步新增 `tone.no-emoji`。你沒提到 claude.ai，所以列入 `skip`，理由寫「是否也要套用未決定」。
- **`canary/probes.yaml`**：`precheck` 要求每條 intent 都有檢查，所以在 P01 加了一個 regex，回覆出現常見 emoji 就算失敗。P01 是一般技術問答，本來就不太會引出 emoji，通過只能算弱證據。

Codex 的全域檔可能與 ChatGPT 設定雙向同步，這條規則也許會一併出現在 ChatGPT。`surfaces.yaml` 記載一般對話是否受影響仍待確認。

接下來由你執行：

1. 跑 `python3 scripts/canary.py precheck`，確認 0 errors。
2. commit 並 merge 後，跑 `scripts/deploy.sh`，規則才會在 home 端生效。

待你決定：claude.ai 要不要也加？我建議加，三個平台的語氣規則目前大致一致。要加的話，我會移除 `skip`，並補上 `surfaces/claude-ai/preferences.md` 與 P01 的檢查範圍。