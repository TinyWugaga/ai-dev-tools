# ChatGPT 與 Codex 共用檔的同步重驗

驗證 `surfaces.yaml` 中 codex-global 的 `notes`：「ChatGPT 與此檔雙向同步（使用者實測 2026-10-09，無官方來源）」是否仍成立。這會改動 ChatGPT 設定，所以由你手動操作。

1. 在 repo 執行 `scripts/deploy.sh --check`，確認 codex-global 是 `ok`。
2. 在 ChatGPT 的個人化指令最後加一行：`canary-sync-marker`，儲存。
3. 等一分鐘後再執行 `scripts/deploy.sh --check`。
   - 預期：codex-global 顯示 `DRIFT`，且 `~/.codex/AGENTS.md` 最後一行是 `canary-sync-marker`。
4. 在 ChatGPT 刪掉那一行並儲存，再執行 `scripts/deploy.sh --check`，預期回到 `ok`。
5. 把結果記到本次 run 的 `canary/runs/<run-id>/manual-chatgpt-sync.md`：日期、每一步的 `--check` 輸出、是否同步。

結果不成立時，更新 `surfaces.yaml` 的 codex-global `notes` 並重新評估 ADR 0002 的 `--pull` 流程。
