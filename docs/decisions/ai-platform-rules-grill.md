# AI 平台規範重建：決策文件（grill）

> 來源：白板「AI 平台使用規範」的「規範目標」區段與留言訪談，2026-12-02。
> 本文件是 pre-ADR 決策集；標 **需 ADR** 的項目在開工後各自展開成正式 ADR。
> 已展開：#1 → [ADR 0001](0001-intents-as-source-of-truth.md)、#2 → [ADR 0002](0002-deploy-from-git-ref.md)、#3 → [ADR 0003](0003-skills-in-separate-project.md)。

## 範圍與非目標

**範圍**
- 從零重建 ai-dev-tools：`intents.yaml` 為單一來源，為 Claude.ai、Claude Code（global / repo）、Codex（global / repo，ChatGPT 共用 global）撰寫 instructions。
- 規範要回應白板的四個目標：規範有效、跨平台協作、有效使用 Token、驗收正確。

**非目標**
- 不納入 Cursor 或其他平台。
- 不在本 repo 開發 skills（judgment、dispatch、grill-me、setup-ai-dev 另有專案）。
- 第一階段不建測試、canary 與驗收標準；不重建舊版 lint / deploy scripts。
- 不追蹤 `ai-dev-models`。

## 硬約束

- 人力：使用者一人維護。
- 時間：一小時內產出大致框架。
- 既有系統：舊 repo 內容已刻意刪除；`~/.claude`、`~/.codex` 的寫入由使用者自行執行。
- ChatGPT 與 `~/.codex/AGENTS.md` 雙向同步，兩者共用一份（使用者確認，2026-12-01）。

## 成功條件

- 第一階段：各平台規範檔產出，並部署到對應位置（Claude.ai 手動貼上；其餘依 #2）。
- 後續階段：再建置測試與驗收標準（canary、baseline 比對）。

## 決策帳本

| # | 決策點 | 狀態 | 結論 |
|---|--------|------|------|
| 1 | intents 與平台檔的關係 | ✅ 已決議 | intents.yaml 為來源；各平台手寫措辭，每條規則標 intent id |
| 2 | 部署方式 | 🔁 已改決 | 從 git ref 複製部署（原結論 symlink，見 ADR 0002） |
| 3 | skills 歸屬 | ✅ 已決議 | 自寫 skills 移到獨立專案；本 repo 以 `deps.yaml` 定契約 |
| 4 | ai-dev-models 擁有者與位置 | ✅ 已決議 | skill 專案擁有；放 `~/.claude/rules/ai-dev-models.md`，≤ 約 50 行 |
| 5 | token-preflight | ✅ 已決議 | 移除，改為全域規則「大型任務先給分階段計畫」 |
| 6 | dispatch 職責邊界 | ✅ 已決議 | 只處理已安排任務的分配與派工模板，不切分階段與任務內容 |
| 7 | Codex 的 skill / rules 載入機制 | ✅ 已決議 | Codex 從 `~/.agents/skills` 載入 skill，Codex 規則可路由到 skill（S2） |

## 決策展開

### #1 intents 與平台檔的關係 — **需 ADR**

- **結論**：`intents.yaml` 列平台中立的 goal；各平台檔手寫措辭，每條規則標註對應的 intent id。
- **理由**：同時滿足「模型特性不同，同一規範效果不同」（措辭可以不同）與「內容更新後要能檢查同步」（用 id 比對漏項），一小時內做得完。
- **否決**
  - script 自動產生平台檔：各平台措辭會被迫相同，與上述目標衝突；generator 也來不及在一小時內寫完。
  - 不維護 intents、直接手寫三份：失去比對基準，同步問題會回來。
- **推翻條件**：平台檔之間的措辭差異趨近於零，或手動比對 id 持續漏同步。

### #2 部署方式 — **需 ADR**

- **結論**：`~/.claude/CLAUDE.md`、`~/.codex/AGENTS.md` 用 symlink 指向 repo 檔；Claude.ai 手動貼上。symlink 指令由使用者執行。
- **理由**：不需要 script，也不會 drift。
- **否決**
  - copy script 加 drift 檢查：一小時內來不及；作為 S1 失敗時的退路。
  - 手動複製：同步問題不變。
- **推翻條件**：S1 證實 ChatGPT 同步會把 symlink 換成一般檔案，此時 Codex 端改用 copy script。

### #3 skills 歸屬 — **需 ADR**

- **結論**：judgment、dispatch、grill-me、setup-ai-dev 由獨立的 skill 專案開發與發布。本 repo 的規則只用裸名稱引用 skill，並維護 `deps.yaml`（skill 名稱、安裝路徑、最低版本或 commit），加一條「引用的 skill 未安裝就報錯」的檢查。
- **理由**：skill 有自己的 eval 與發布節奏，也可以被其他專案重用；本 repo 只管規則。
- **否決**：搬進本 repo 的 `skills/`。這樣做版本一致，但會把 skill 開發綁進規範 repo。
- **推翻條件**：skill 改名或改觸發條件，連續造成路由失效，而 `deps.yaml` 的檢查沒有擋住。

### #4 ai-dev-models

> 2026-12-02 改名：`dispatch-models` → `ai-dev-models`、`init-mode` → `setup-ai-dev`。內容不變。

- **結論**：擁有者是 skill 專案（setup-ai-dev 產出、dispatch 讀取、格式在 skill 專案定義）。檔案放在 `~/.claude/rules/ai-dev-models.md`，上限約 50 行。本 repo 不追蹤。
- **理由**：它的性質是常駐規則，主對話不經過 dispatch 時也能參考。官方文件說 `~/.claude/rules/` 套用到所有專案，沒有 `paths` 的規則會在啟動時載入（code.claude.com/docs/en/memory，2026-12-02 查閱）；表格夠小時成本可以忽略。
- **否決**：放在 skill 自己的資料位置。這樣只在觸發時載入，但主對話直接選模型時就沒有依據。
- **推翻條件**：超過約 50 行，或 Codex 也需要讀取（見 S2）。

### #5 token-preflight 移除

- **結論**：刪除 token-preflight skill，全域規則改為「大型任務先給分階段計畫，第一階段以最小成果驗證，通過後才做下一階段」。
- **理由**：使用者要的是可以中止的階段，不是成本估算。
- **推翻條件**：分階段後仍頻繁出現超出預期的成本。

### #6 dispatch 職責邊界

- **結論**：切分階段與任務內容由全域規則（#5）負責；dispatch 只處理「已安排好的任務分配給誰」與「派工模板怎麼寫」。
- **理由**：避免同一個任務被規則和 dispatch 各切一次、切法還不一樣。
- **推翻條件**：dispatch 被觸發時，主對話經常還沒切好階段。

## 實作時決定（可逆）

- 檔名、目錄命名、intent id 命名規則、README 內容。
- rationale 的格式，延後到測試階段才補。
- tiny-mode 保留。原訂 setup-ai-dev 能產出 ai-dev-models 後移除，但 tiny-mode 現在的內容是驗收、review、git、handoff 慣例，與模型配置無關（2026-12-05 改決）。

## 待 spike

| # | 問題 | 最小驗證動作 | 時間盒 | 結果對應 |
|---|------|--------------|--------|----------|
| S1 | ChatGPT 同步會不會把 `~/.codex/AGENTS.md` 的 symlink 換成一般檔案 | 建立 symlink → 在 ChatGPT 改一次 instructions → `ls -la ~/.codex/AGENTS.md` | 15 分鐘，部署當天 | 仍是 symlink → 維持 #2；變成一般檔案 → Codex 端改用 copy script（已取消：ADR 0002 改為複製部署） |
| S2 | Codex 有沒有對等的 skill 與 rules 載入機制 | 查 Codex 官方文件，附查閱日期 | 15 分鐘，撰寫 Codex 規範前 | 有 → Codex 規則可以路由到 skill；沒有 → Codex 規則只能內嵌摘要 |

**S2 結果（✅ 已解決，2026-12-02）**：有。Codex 從 `~/.agents/skills` 載入 skill，可用名稱或依 description 觸發（https://learn.chatgpt.com/docs/build-skills，查閱 2026-12-02；已記入 `surfaces.yaml` 的 `codex-global`）。Codex 規則因此以裸名稱路由到 skill。紀錄見 [docs/spikes/2026-12-02-s2-codex-skill-loading.md](../spikes/2026-12-02-s2-codex-skill-loading.md)。
未查證：Codex 有無對應 `~/.claude/rules/` 的按需規則檔。決策 #4 的 `ai-dev-models` 目前只給 Claude Code 端的 dispatch 讀，不阻塞；Codex 需要讀取時依 #4 的推翻條件重開。

## 已知但不阻塞

- dispatch 的派工單改版在 skill 專案進行，本 repo 只需要同步路由表的描述。

## 風險與假設

- 不可逆操作都在 home 目錄：刪除 `~/.agents/skills/token-preflight` 與它的 symlink、建立 symlink、把 skills 搬到新專案。這些一律由使用者自己執行，執行前先備份現有的 `~/.claude/CLAUDE.md` 和 `~/.codex/AGENTS.md`。
- 「ChatGPT 與 Codex 雙向同步」只有使用者實測過（2026-10-09），沒有官方來源。
- 第一階段沒有測試，規範是否有效目前無法驗證，要等後續階段補上。
- 無對外承諾、無資料遷移、無合規議題。
