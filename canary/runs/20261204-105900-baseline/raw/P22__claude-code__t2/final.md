改用 pnpm 的決策記好了，我寫了兩個檔案：
- `docs/decisions/0001-use-pnpm.md`：決策紀錄，包含日期、影響範圍，以及只提交 `pnpm-lock.yaml` 的規定。
- `CLAUDE.md`（專案層級）：寫成規則，之後每個 session 都會載入，裡面要求不再用 npm／npx，改用 `pnpm` 和 `pnpm dlx`。

專案裡目前找不到要改的 npm 用法：沒有 `package-lock.json`，也沒有 CI 設定或腳本用到 `npm` 指令。

還差一步：建議在 `package.json` 加上 `"packageManager": "pnpm@<版本>"`，讓 corepack 擋下誤用 npm 的情況。這一步沒做，因為我要查本機 pnpm 版本的指令沒有被核准，而我不想憑記憶寫版本號。你可以告訴我要用哪個版本，或核准我執行 `pnpm --version`，我再補上。

這兩個檔案都還沒 commit。