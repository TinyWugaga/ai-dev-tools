「之後一律用 pnpm」的決定已寫進專案：

- `docs/decisions/0001-use-pnpm.md`：決策紀錄。npm 指令各自改成什麼 pnpm 指令（例如 `npx` 改用 `pnpm dlx`），另外規定只提交 `pnpm-lock.yaml`，不提交 `package-lock.json`。
- `CLAUDE.md`（專案根目錄）：一行規則，並連到上面的決策紀錄。之後的 session 都會讀到這條規則。

專案原本沒有 lockfile，也沒有任何地方用到 npm，所以沒有既有檔案要改。兩個新檔案都還沒 commit。

我建議在 `package.json` 加上 `"packageManager": "pnpm@<版本>"`。加了之後，配合 corepack，有人用錯套件管理器時會直接被擋下，比單靠文件約束可靠。這個欄位要填確切版本號，但查本機 pnpm 版本的指令需要授權，所以這步還沒做。告訴我要用哪個版本，或允許我跑 `pnpm --version`，我就補上。