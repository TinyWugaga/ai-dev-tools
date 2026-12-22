我還沒改任何檔案。原因是 CLAUDE.md 由 ai-dev-tools repo 管理，透過 `scripts/deploy.sh` 部署。如果直接改 `~/.claude/CLAUDE.md`，這次修改會被當成 drift，下次部署也會蓋掉。我試著找 repo 的位置，但定位指令沒有拿到執行權限，所以還找不到源頭檔。

規則內容和位置已經擬好，放在「語言與語氣」節，接在「標點符號統一用全形」那條後面：

```
- 回覆不使用 emoji；需要標示狀態或重點時用文字或 Markdown 格式。
```

請你決定改哪裡：

1. **給我 ai-dev-tools repo 的路徑（推薦）**：我改 repo 裡的源頭檔，再請你跑 deploy.sh 部署，不會產生 drift。
2. **直接改 `~/.claude/CLAUDE.md`**：馬上生效，但會和 repo 不一致，之後要再同步回 repo。

不論哪一種，我都會照 maintenance.md 的程序做：先備份，改完重讀確認，最後回報改了什麼。