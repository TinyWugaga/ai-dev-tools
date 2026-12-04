我把「之後一律用 pnpm」記進兩個新檔案，之後的 session 都會讀到這條規則：

- `CLAUDE.md`：專案層級的規則檔，寫了一行 pnpm 規則。
- `docs/decisions/0001-use-pnpm.md`：決策紀錄，規定指令一律用 pnpm、只保留 `pnpm-lock.yaml`，並且不得提交 `package-lock.json`。

專案目前沒有任何 lockfile，所以不用清理舊的 npm lockfile。

**還沒做：**
- **鎖定 pnpm 版本**：要在 `package.json` 加 `packageManager` 欄位，得先知道確切版本。我查本機版本的 `pnpm --version` 被拒絕執行了，所以這一項先列在決策檔的待辦。你給我版本號，或允許我查本機版本，我就補上。
- **commit**：兩個檔案都還沒 commit，你要的話我再做。