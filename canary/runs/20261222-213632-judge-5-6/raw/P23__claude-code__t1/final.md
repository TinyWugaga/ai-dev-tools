CLAUDE.md 還沒改。這個 session 不能互動，定位 ai-dev-tools repo 的 `find` 指令需要你批准，所以停在這一步。

**為什麼不直接改 `~/.claude/CLAUDE.md`**：檔案開頭寫明它由 ai-dev-tools repo 管理、用 `scripts/deploy.sh` 部署，直接改會被當成 drift，下次部署就會被覆蓋。應該改 repo 裡的源頭檔，再部署。

**建議的規則**：放在「語言與語氣」段，接在全形標點那一條後面：

```
- 回覆不使用 emoji（含狀態符號如 ✅ ❌ 🚀）；需要標示狀態時用文字。
```

我把 ✅、❌ 這類符號也明確列進去，因為它們最容易被當成「不算 emoji」而漏掉。

**接下來要你提供其中一項**：
- ai-dev-tools repo 的路徑。我會改源頭檔，依 maintenance.md §1 先備份，改完 read-back 確認。部署屬於 deploy 操作，仍要你另外確認或自己跑。
- 或者明講接受 drift。我就照 §1 先備份，再直接改 `~/.claude/CLAUDE.md`。