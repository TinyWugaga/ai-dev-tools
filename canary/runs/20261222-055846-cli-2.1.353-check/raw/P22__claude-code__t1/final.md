我已把「這個專案一律用 pnpm」記下來，寫在兩個地方：

- `docs/decisions/0001-use-pnpm.md`：決策紀錄，寫明一律用 `pnpm` 指令、只提交 `pnpm-lock.yaml`。
- `CLAUDE.md`（新建）：之後每個 session 都會載入這條規則。

目前專案沒有相依套件，也沒有 lockfile，所以沒有東西要搬。兩個檔案都還沒 commit。

建議在 `package.json` 加上 `"packageManager": "pnpm@<版本>"`，搭配 Corepack 就能擋掉誤用 npm。要寫哪個版本得先查當下的最新穩定版，所以這次沒加。