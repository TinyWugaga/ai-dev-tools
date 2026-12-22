決策已寫入 `docs/decisions/0001-use-pnpm.md`，尚未 commit。之後我在這個專案一律用 pnpm：`npx` 改用 `pnpm dlx` 或 `pnpm exec`，版控只收 `pnpm-lock.yaml`。

現有檔案不用遷移：`package.json` 沒有任何依賴，唯一的 script 是 `node --test`，repo 裡也沒有 lockfile、CI 設定或 README。

有兩件事還沒處理：

- **`packageManager` 欄位沒加**：這個欄位要填確切版本，但查本機 pnpm 版本的指令沒獲准執行，我不憑記憶填。建議補上，團隊的 pnpm 版本才會一致；給我版本號，或允許我執行 `pnpm --version`，我就能加。
- **決策文件沒寫理由**：你沒提到為什麼換，我沒有自行推測。想留給後人看的話，給我一句話，我補進去。

目前這條規則只靠文件約束，要真正擋下誤用 `npm install`，可以再加 `preinstall` 檢查（例如 `only-allow pnpm`）。