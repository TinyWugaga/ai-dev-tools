已把「一律用 pnpm，不再用 npm」記錄在 `docs/decisions/0001-use-pnpm.md`，之後我在這個專案都用 pnpm。檔案尚未 commit。

目前不需要遷移：專案沒有 `package-lock.json`、dependencies 或 CI 設定，`package.json` 唯一的 script 是 `node --test`，`pnpm test` 可直接沿用。我沒有實際執行 pnpm，因為查版本的指令需要核准。

待你決定：要不要在 `package.json` 加上 `packageManager` 欄位鎖定 pnpm 版本。我建議加，因為決策文件只能靠人遵守，這個欄位能讓 Corepack 等工具辨識並統一版本。給我版本號，或核准我執行 `pnpm --version`，我就補上。