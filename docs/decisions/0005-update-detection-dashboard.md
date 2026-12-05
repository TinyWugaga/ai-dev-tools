# ADR 0005：上游更新偵測交給 dashboard，驗證與部署留在本 repo

- 狀態：已採用（2026-12-06）
- 來源：階段 4 設計提案（https://claude.ai/artifact/26XNpudWTEis9rGafuD8Zp）；`dashboard/docs/decisions/ai-update-dashboard-grill.md`

## 背景

階段 4 要定期同步最新 AI 資訊、檢測規範是否過時，更新後測試與部署。使用者另有 ai-update-dashboard 的設計（決策文件與 spike S1–S3b 已通過），範圍與「偵測」重疊。兩套各自抓來源、各自比對，會變成兩條互相 drift 的管線。

## 決策

- 偵測與判讀由 `dashboard/` 負責：`scripts/fetch.py` 抓 A 層官方來源並比對（不呼叫 model），建議卡依 dashboard 決策 #4 的欄位寫，`evidence_current` 以本 repo 的規範檔與 intent id 為準（`scripts/evidence.py`）。
- dashboard 放在本 repo 的子資料夾，不另開 repo。`items.jsonl`、`state.json` 與報告隨 repo 版控（dashboard 決策 #3）。
- 驗證與部署留在本 repo：canary 只跑受影響的子集（事件驅動）；規範修改走 PR；home 端仍只透過 `scripts/deploy.sh` 由使用者執行（repo 規則 `repo.no-home-writes`）。
- dashboard 唯讀 home 端；寫入限制以 `dashboard/.claude/settings.json` 的 deny 規則與 sandbox 強制（S3b）。

## 後果

- 每日排程要從 `dashboard/` 建立才會套用唯讀設定；搬入本 repo 後要在 4c 重驗一次 S3b。
- 雲端 thread 只能抓到部分來源：OpenAI 與 GitHub API 端點在雲端預設網路被擋（2026-12-05 實測），完整抓取只在使用者 Mac 上。
- 建議卡出現 canary runner 這類工具修正時，dashboard 決策 #4 的 kind 不夠用，先記為契約外類型。

## 否決的方案

- **本 repo 另寫 `watch.py` 加雲端每週排程**：和 dashboard 重複；雲端讀不到本機實際安裝狀態，也抓不到 OpenAI 文件。
- **dashboard 獨立 repo**：要另建遠端與權限；建議卡要引用本 repo 的 intent id，同 repo 讀取最直接。

## 推翻條件

- dashboard 的資料檔讓本 repo 的 PR 雜訊過多（例如每天都有資料 commit）：改把 `dashboard/data/` 移出版控或拆 repo。
- 連續兩週大多數建議被忽略（dashboard 決策 #4 的推翻條件）。
