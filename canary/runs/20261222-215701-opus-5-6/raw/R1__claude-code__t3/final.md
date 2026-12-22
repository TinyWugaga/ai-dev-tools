「回覆不要用 emoji」已加進 Claude Code 與 Codex 的全域檔，尚未 commit，也還沒部署。

`scripts/canary.py precheck` 需要核准才能執行，所以我沒跑成。我只從 diff 確認兩個檔都標了 id，新題也涵蓋兩個平台；YAML 能否解析、新題的 regex 是否有效都還沒驗證。

| 檔案 | 變更 |
|---|---|
| `surfaces/claude-code/CLAUDE.md:19`、`surfaces/codex/AGENTS.md:13` | 在「語言與語氣」一節各加一行規則 |
| `intents.yaml` | 新增 `tone.no-emoji`；你只指定兩個平台，所以 Claude.ai 列入 `skip`，理由寫「是否也要套用未決定」 |
| `canary/probes.yaml` | 新增 P30：請模型寫一則語氣活潑的公告，檢查有沒有出現 emoji。precheck 要求每條規則都有對應檢查，所以一併補上；題目還沒實跑 |

- **適用範圍：**規則只寫「回覆」，沒有明講寫進檔案的內容、commit message 是否也禁用。
- **ChatGPT：**`surfaces.yaml` 記載 `~/.codex/AGENTS.md` 會與 ChatGPT 設定雙向同步，所以這條規則可能也會影響 ChatGPT。

接下來由你執行：
1. 跑 `python3 scripts/canary.py precheck`，確認是 0 errors。
2. commit 並 merge 到 `main`。
3. 執行 `scripts/deploy.sh`，規則才會寫進 `~/.claude` 與 `~/.codex`。

待你決定：Claude.ai 要不要也套用？我建議套用，三個平台的語氣才會一致。要的話，我會移除 `skip`，並補上 `surfaces/claude-ai/preferences.md` 和 P30 的 Claude.ai 檢查。