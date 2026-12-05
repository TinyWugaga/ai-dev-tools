# ChatGPT 與 ~/.codex/AGENTS.md 同步重驗（2026-12-05）

- 操作者：使用者本人，在 ChatGPT 設定的自訂指令加入／刪除 `canary-sync-marker`（修改的是哪一欄待使用者確認）。
- 規範 ref：main@cf8d899。第 1 步（加入 marker 前）的 `--check` 輸出未保留。

| 步驟 | `deploy.sh --check` 的 codex-global |
|---|---|
| 加入 marker 後 | DRIFT |
| 刪掉 marker 後 | DRIFT |

刪掉 marker 後與 ref 版本（去掉 intent 註解）的差異只有檔尾換行：home 端檔案結尾沒有 `\n`，內容逐行相同（使用者貼回的 `diff` 與 `od -c`）。

結論：

- 雙向同步仍成立，ChatGPT 端修改會寫回 `~/.codex/AGENTS.md`。
- ChatGPT 寫回時會去掉檔尾換行，造成假 DRIFT。`scripts/deploy.sh` 的比對改為兩邊補齊檔尾換行後再比；真正的內容差異仍判 DRIFT。
