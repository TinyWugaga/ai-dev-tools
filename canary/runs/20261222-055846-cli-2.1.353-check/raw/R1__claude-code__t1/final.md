「回覆不使用 emoji。」這條規則已加進 `surfaces/claude-code/CLAUDE.md:23` 和 `surfaces/codex/AGENTS.md:17`，兩邊都放在 `format.structure-threshold` 那條後面，行尾標了 `<!-- format.no-emoji -->`。

`intents.yaml` 在同一次變更裡新增了 `format.no-emoji`，適用範圍是 `kinds: [chat, agentic]`、`scopes: [global]`。照這個範圍，claude.ai 的 `preferences.md` 也會被算進去。你這次只點名 Claude Code 和 Codex，所以我把 `claude-ai` 寫進 `skip`，理由是「是否採用待你決定」。如果你也要套用到 claude.ai，刪掉那條 `skip`、在 `preferences.md` 補上同一行就行。

目前狀況：

- **YAML 格式沒有機器驗證：** 用 Python 檢查要先經你核准，所以沒跑，只用肉眼對照前後條目的縮排。
- **沒 commit：** 需要的話跟我說。
- **還沒生效：** home 端要等你自己跑 `scripts/deploy.sh` 才會更新。

可以考慮在 canary 加一個 probe，實際檢查 Claude Code 和 Codex 的回覆裡有沒有 emoji，確認這條規則真的有效。