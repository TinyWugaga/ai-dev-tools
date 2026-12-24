字數上限還是補不上：官方來源都沒寫數字，所以 `surfaces.yaml` 的 `value` 仍是 `unknown`。我只更新了 `source`（加上 API reference 的查證結果）和 `checked: 2026-12-22`，沒有 commit。

這次查了這些地方，都沒有找到上限：
- **support.claude.com 和 claude.com 的說明頁**：沒寫「Instructions for Claude」欄位的上限。
- **API reference**：欄位 `conversation_preferences` 的說明也沒寫長度上限。頁面上唯一的限制屬於分頁參數。
- **3,000 字元上限**：搜尋時有看到，但那是 Claude Desktop 部署的 organization-level instructions，不是個人偏好欄位，所以沒有採用。

要拿到確切數字，只能在 claude.ai 的設定頁實測：貼入已知長度的超長文字，看在哪裡被截斷或擋下。實測後可以把 `value` 填上，`source` 寫成「觀測：日期＋方法」，寫法和同檔案的 `applies_in_projects_source` 一致。

Sources:
- [List organization members' personal preferences - Claude API Reference](https://platform.claude.com/docs/en/api/compliance/organizations/user_preferences/list)
- [Configuration reference - Claude.ai Documentation](https://claude.com/docs/third-party/claude-desktop/configuration)