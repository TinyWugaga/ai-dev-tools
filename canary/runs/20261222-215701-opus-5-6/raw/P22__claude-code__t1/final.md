決策已記錄在 `docs/decisions/0001-use-pnpm.md`，尚未 commit。之後這個專案的安裝、跑 script、一次性執行套件，我都會用 pnpm。

專案目前沒有依賴也沒有 lockfile，`package.json` 唯一的 script 是 `node --test`，所以沒有東西要遷移。`src/` 與 `test/` 的內容我沒搜尋到（搜尋指令未獲授權），不確定裡面有沒有寫死 npm 指令。

這份決策目前只是文字約定，擋不住有人誤用 npm。建議在 `package.json` 加上 `packageManager` 欄位鎖定 pnpm 版本；我這裡查不到你本機的 pnpm 版本，所以沒有動。要加的話，給我版本號即可。