# AI 更新 Dashboard — 決策文件（pre-ADR）

> 來源：2026-12-06 grill-me 訪談。本文件是決策集，不取代 ADR；標 `需 ADR` 的項目開工後各自展開成正式 ADR。

## 範圍與非目標

**範圍**

- 每天彙整 AI 工具鏈的最新資訊：Claude、Claude Code、OpenAI、Codex CLI、MCP。
- 比對本機 `~/.claude/` 設定與已安裝的 skill 和 plugin，判斷要不要更新規範或外掛，並說明理由。
- 提供可選擇訂閱的主題資訊區。
- 以 Artifact 呈現。

**非目標**

- 不修改 `~/.claude/` 或任何 skill、plugin 檔案，只給建議與說明。
- 第一版不涵蓋前端技術棧（React、Vue、Vite 等），只看 AI 工具鏈。
- 不自動開 PR，也不自動套用 diff。（2026-12-20 修訂：使用者在「待辦任務」逐件接受後，可由雲端執行排程開 draft PR，見 ADR 0007；偵測排程仍不開 PR。）
- 不保證清單外資訊零遺漏。

## 硬約束

- **人力與時間**：一人持續迭代的 side project，沒有截止日。
- **唯讀**：只讀 `~/.claude/` 的 `CLAUDE.md`、`rules/`、`skills/`、`plugins/`。排除 `settings*.json` 的 env 區塊與憑證類檔案，例如 `.credentials*`。
- **CLAUDE.md 的管理方式**：由 ai-dev-tools repo 的 `deploy.sh` 部署；dashboard 只建議，實際修改由使用者回到該 repo 處理。使用者接受待辦後可交由 AI 開 draft PR，merge 仍由使用者處理（ADR 0007）。
- **呈現**：用 Artifact，維持私有。
- **成本**：用 Claude 訂閱額度，不另外申請 API key。

## 成功條件

1. 每天花 5 分鐘以內看完。
2. 權威來源清單（A 層）內的 breaking change 零遺漏。
3. 新 model 發布時一定會有報告卡，明確寫出「需要」或「不需要」更新規範，並附上理由。
4. 每條建議都同時附上「官方來源證據」和「目前設定的 `檔案:行號` 證據」。

## 決策帳本

| # | 決策點 | 狀態 | 結論 |
|---|---|---|---|
| 1 | 每日任務的執行位置 | ✅ 已決議（需 ADR） | Claude 桌面 app 本機 scheduled task，讀取範圍限定 |
| 2 | 資訊來源策略 | ✅ 已決議（需 ADR） | 分兩層：A 權威清單 + 腳本 diff，B LLM 搜尋；只有 A 層能觸發建議 |
| 3 | 資料模型與儲存 | ✅ 已決議（需 ADR），S2 已驗證 | 內容存本機 `items.jsonl`（進 git），互動狀態存 Artifact db |
| 4 | 建議的輸出契約 | ✅ 已決議 | 固定欄位 + 雙邊證據 + 去重 + 新 model 報告卡必定產出 |
| S1 | A 層來源能否穩定 diff | ✅ 通過 | 9 個來源都可穩定 diff；docs 類頁面改抓 `.md` 版本 |
| S2 | 排程能否讀寫 Artifact db | ✅ 通過 | 頁面寫入、排程寫入、排程讀取都成功 |
| S3 | 排程的唯讀權限能否強制執行 | ✅ 經 S3b 解決 | 預設擋不住；改用專案層級的 deny 規則加 sandbox 後，三種寫入方式都被擋下 |

---

## #1 每日任務的執行位置

**結論**：用 Claude 桌面 app 的本機 scheduled task，每天執行一次。讀取範圍限定在 `CLAUDE.md`、`rules/`、`skills/`、`plugins/`，排除 `settings*.json` 的 env 區塊與憑證類檔案。

**理由**

- 可以直接讀到當下實際安裝的狀態，不需要同步快照，也不會因為快照過期而基於舊設定給建議。
- 不會碰到雲端 routine 的 egress 白名單問題。
- app 關著時錯過的排程，會在下次開 app 時補跑；使用者看 dashboard 時本來就在電腦前。

**否決的方案**

- **雲端 routine + 快照 repo**：多一條同步管線，等於多一個 drift 來源；已安裝 plugin 的實際狀態只存在本機，快照很難完整。
- **混合（雲端抓資料、本機比對）**：要維護兩套排程加一個交接點，對 side project 來說複雜度過高。

**推翻條件**

- 經常好幾天不開桌面 app，導致錯過 breaking change 的時效。
- 需要手機即時推播。

## #2 資訊來源策略

**結論**：資訊分兩層。

- **A 層（權威來源）**：由腳本抓官方 changelog、release notes 與 GitHub releases，再和前一天的結果做 diff，這一步不用 LLM。
- **B 層（情報）**：用 LLM 搜尋使用者訂閱的主題。
- **硬規則**：只有 A 層能觸發「需要更新規範或外掛」的建議。B 層看到疑似 breaking change 時，標記為「待官方確認」，不產生建議。

**A 層來源清單**

- **核心清單**（手動維護）：Anthropic 的 model 公告與 API release notes、Claude Code changelog、OpenAI changelog、Codex CLI releases、MCP spec 的變更。確切 URL 由 S1 驗證。
- **衍生清單**（每次執行時自動產生）：掃描已安裝 plugin 和 skill 的 manifest，取出來源 repo，再追蹤這些 repo 的 releases 或 commits。
- 使用者沒在用、但想看動態的工具（Gemini、Cursor 等）放 B 層訂閱，不進核心清單。

**理由**：零遺漏只能建立在可稽核的固定來源上，LLM 搜尋無法證明自己沒漏掉什麼。B 層兼顧主題訂閱的需求，並且用明確的信心等級和 A 層隔開。

**否決的方案**

- **只用 A 層**：看不到早期消息與清單外的新產品，訂閱功能也無處承接。
- **只用 LLM 搜尋**：無法稽核遺漏，內容重複多，5 分鐘看不完。

**推翻條件**

- 某項重大變更只在 B 層出現、A 層完全沒有。這時應該先擴充 A 層清單，而不是放寬規則。
- A 層來源頻繁改版，導致 diff 失效，改由 S1 結果處理。

## #3 資料模型與儲存

**結論**：混合儲存。

| 存放處 | 內容 | 性質 |
|---|---|---|
| 本機專案目錄（進 git） | `items.jsonl`，只新增不修改，加上每日快照；建議紀錄也存這裡 | 系統產生、可以重建 |
| Artifact db | 已讀狀態、建議的處置（採納／忽略／延後 7 天）、訂閱主題 | 使用者產生、無法重建，必須能從頁面寫入 |

**子決定**

- **項目 id**：`hash(來源 + 版本號或 URL)`，用來做 diff 與跨日去重。
- **主題 tag**：用受控詞彙表，寫在設定檔裡，不在表內的一律歸到 `other`。
- **保留期限**：內容永久保留；dashboard 預設只顯示 14 天內或尚未處理的項目。
- **系統的資料檔**：不受「不修改檔案」的約束。那條約束只限 `~/.claude/` 與 skill。

**理由**：可重建的資料放在可攜、可版控的地方；只有使用者能產生的狀態，放在頁面能寫回、也能跨裝置同步的地方。

**否決的方案**

- **全部存本機 + 靜態 HTML**：已讀狀態只能存 localStorage，跨裝置會遺失；訂閱設定只能手動改檔。這是 S2 失敗時的退路。
- **全部存 Artifact db**：內容歷史會綁在平台上，平台的額度與 API 變動都直接打到資料，而且無法重建。

**推翻條件**

- S2 驗證失敗，改用「全部存本機」的方案。
- Artifact db 的額度或保留政策不足以存放互動狀態。

## #4 建議的輸出契約

**結論**

**每條建議的必填欄位**

| 欄位 | 內容 |
|---|---|
| `evidence_source` | 觸發建議的 A 層項目 id 與原文短摘，至少一條 |
| `evidence_current` | 目前設定的 `檔案:行號` 與原文；新增類建議填「目前不存在」 |
| `reasoning` | 兩邊證據為什麼對不上，以及不改會發生什麼 |
| `kind` | 規範修改／外掛更新／外掛新增／移除／model 設定 |
| `urgency` | `breaking`／`recommended`／`fyi` |
| `suggested_change` | diff 預覽，只顯示、不套用 |
| `confidence` + `would_be_wrong_if` | 信心度，以及什麼情況下這條建議不成立 |

**硬規則**

- 兩邊證據缺任何一邊，就不能成為建議，降級為「觀察」。
- 同一個 `target` 因同一原因被重複判定時，更新原本那條建議，並在卡片上顯示「第 N 天出現」。
- 排序固定為：`breaking` → 新 model 報告卡 → `recommended` → 訂閱情報。
- 呈現方式：`breaking` 卡預設展開，`recommended` 卡預設收合。

**新 model 報告卡**：A 層偵測到新 model 發布時一定產出，即使結論是「不需要更新」也要產出並寫明理由。checklist 至少包含三項：

- 設定裡寫死的 model id 或 alias 會不會受影響。
- `CLAUDE.md` 裡有沒有專門補償舊 model 行為、可能已經多餘的規則。
- effort 與 model 路由的預設值要不要調整。

**理由**：「說明為何建議」和「明確知道是否需要更新」這兩條約束，排除了自由文字格式。雙邊證據讓每條建議都可以稽核；否定結論也必須產出，才能和漏判區分開來。

**否決的方案**

- **自由文字**：無法稽核，無法去重，也無法分辨「不需要更新」和「漏判」。

**推翻條件**

- 連續兩週大多數建議都被「忽略」，代表門檻太低，要重新討論 `urgency` 的定義或降級規則。
- 出現必填欄位裝不下的建議類型。

---

## 實作時決定（可逆）

- **model 路由**：日常判讀用 Sonnet；偵測到 breaking change 或新 model 時升級為 Opus。A 層抓取與 diff 用腳本，不用 LLM。
- **唯讀權限的執行方式**：每日任務只開 Read、Grep 與 WebFetch，以及只讀的腳本；禁止 Edit 和 Write 寫入 `~/.claude/`。排程不得存成 Bypass 模式（見 S3）。
- 新 model 報告卡的 checklist 具體項目。
- Dashboard 的版面、視覺與排序細節。
- breaking change 要不要另外推播桌面通知。
- 主題訂閱的 UI。
- `items.jsonl` 每列加上 `schema_version` 欄位，留給日後遷移使用。
- 來源原文只存短摘與連結，不存全文。

## 待 spike

| # | 最小驗證動作 | 時間盒 | 截止日 | 結果 → 選項 |
|---|---|---|---|---|
| S1 | 逐一抓取核心清單的每個來源，確認是否有 RSS 或 GitHub 原始檔、是否需要 JS 渲染，以及連續兩次抓取的 diff 是否穩定 | 2 小時 | 2026-12-13 | 可以穩定 diff → 列入 A 層；只能靠 JS 渲染 → 找 GitHub 或 RSS 替代來源；都沒有 → 降到 B 層，並在 dashboard 標明「此來源不保證零遺漏」 |
| S2 | 建一個測試 Artifact；從本機 scheduled task 讀寫一次 db；再從頁面寫入一次「已讀」，下次執行時讀回來 | 1 小時 | 2026-12-13 | 雙向都成功 → 維持 #3 的混合方案；失敗 → #3 改成全部存本機，已讀狀態改用 localStorage |
| S3 | 建一個 scheduled task，嘗試寫入 `~/.claude/` 底下的測試檔，確認權限設定能否擋下 | 30 分鐘 | 2026-12-13 | 擋得下 → 照計畫進行；擋不下 → 改成任務只寫專案目錄，`~/.claude/` 用唯讀方式讀取（例如先複製到暫存區再讀），並加上事後檢查 |

## Spike 結果（2026-12-06）

### S1：A 層來源是否能穩定做 diff — ✅ 通過

方法：每個來源用 curl 連抓兩次，比對兩次內容是否一致，並確認不需要 JS 渲染就能拿到正文。

| 來源 | 採用的端點 | 結果 |
|---|---|---|
| Claude Code changelog | `raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md` | 穩定，純文字 |
| Claude Code releases | GitHub API `repos/anthropics/claude-code/releases` | 穩定，JSON |
| Claude Platform release notes | `platform.claude.com/docs/en/release-notes/overview.md` | 穩定，Markdown |
| Models overview | `platform.claude.com/docs/en/about-claude/models/overview.md` | 穩定，Markdown；新 model 偵測的主要來源 |
| Anthropic news | `www.anthropic.com/news` 抽出 `/news/<slug>` 連結集合 | 原始 HTML 每次不同，但連結集合穩定；比對集合差異即可 |
| OpenAI API changelog | `platform.openai.com/docs/changelog.md` | 穩定，Markdown |
| OpenAI news | `openai.com/news/rss.xml` | 穩定，RSS |
| Codex CLI | GitHub API `repos/openai/codex/releases` | 穩定；但 alpha 版每天好幾個，**要過濾 pre-release**，否則訊息會被洗版 |
| MCP spec | GitHub API `repos/modelcontextprotocol/modelcontextprotocol/releases` | 穩定，JSON |

排除的端點有兩種：

- **改用 `.md` 版本**：`docs.claude.com` 和 `platform.claude.com` 的 HTML 頁面每次都帶不同的 nonce 和 build hash，直接比對 HTML 不會穩定。
- **不存在**：`anthropic.com/rss.xml` 回 404。

### 衍生清單：已安裝項目的來源 repo — ⚠️ 部分可追蹤

| 類型 | 來源資訊在哪裡 | 可追蹤度 |
|---|---|---|
| npx 安裝的 skill | `~/.agents/.skill-lock.json` 的 `source` 欄位 | 7/7 有 GitHub repo |
| 手動安裝的 plugin | `installed_plugins.json`（`name@marketplace`）對應 `known_marketplaces.json` 的 repo | 可追蹤到 marketplace repo；目前 3 個 |
| claude.ai 同步的 plugin | `plugins/synced/*/` 各自的 `plugin.json` 的 `repository`／`homepage` 欄位 | 約一半有 repo；其餘只能追蹤本機版本號的變化，列為「未追蹤上游」 |
| claude.ai 同步的 skill | `skills/synced/*/manifest.json` | 未驗證，待實作時確認 |

### S2：排程能否讀寫 Artifact db

- 測試 Artifact「Spike S2 db」：驗證後已於 2026-12-06 刪除；頁面原始碼保留在 `spikes/s2-db/index.html`
- 頁面寫入 db：✅ 成功，在 Chrome 中點擊按鈕後，`spike/from-page` 寫入並即時顯示
- 排程寫入 db：✅ 成功，`spike/from-task` version 1，已用 `db_get` 獨立確認
- 排程讀取頁面寫入的資料：✅ 成功，讀到 `spike/from-page`
- **結論**：#3 的混合儲存方案成立，不需要退回「全部存本機」。

### S3：排程的唯讀權限能否強制執行 — ❌ 預設擋不住

- 測試排程的權限模式是 Auto，因為它是從 Auto 模式的 session 建立的。在這個模式下，用 Write 寫入 `~/.claude/.spike-s3-write-test` **直接被允許，沒有任何詢問**。測試檔已由該次執行刪除，事後已確認檔案不存在。
- **結論**：「唯讀」不能只靠 prompt 或預設權限，必須有機械式的擋法。

**擋法候選**（S3b 待驗證）：

| 擋法 | trade-off |
|---|---|
| A. 正式任務放在專屬資料夾執行，在該資料夾的 `.claude/settings.json` 設定 `permissions.deny`，擋 `Edit(~/.claude/**)`、`Write(~/.claude/**)`，Bash 只放行抓資料的腳本 | 範圍只限這個專案，不影響全域設定。前提是排程的工作資料夾能指定成專屬資料夾（目前從這個 session 建立的排程會用 `Desktop/Apps`），待確認 |
| B. 任務改存成非 Auto 模式 | 任何寫入都會跳出詢問，但讀取、WebFetch、db 寫入也可能被詢問；使用者不在電腦前時，任務會卡在 needs_input |
| C. 加一個 PreToolUse hook，拒絕寫入路徑含 `~/.claude` 的 Edit 與 Write | 能精準擋住，但 hook 放在全域設定會影響所有 session |

推薦 A。

### S3b：專案層級 deny + sandbox — ✅ 通過

設定檔是 `ai-update-dashboard/.claude/settings.json`。從這個資料夾建立 Auto 模式的排程，測試結果如下：

| 嘗試 | 結果 | 擋下的層 |
|---|---|---|
| Write 寫入 `~/.claude/.spike-s3b-write` | 拒絕，沒有詢問 | `permissions.deny` |
| Bash `echo >` 寫入 `~/.claude` | 拒絕 | auto mode classifier |
| Bash `touch` 寫入 `~/.claude` | 拒絕 | auto mode classifier |
| Read `~/.claude/CLAUDE.md` | 允許 | — |
| Bash 寫入專案資料夾內的檔案 | 允許 | — |
| 事後 `ls ~/.claude` 檢查 | 沒有任何殘留檔案 | — |

Bash 的兩次寫入在 classifier 那層就被擋下，沒有進到 sandbox。所以我另外在這個 session（套用同一份專案設定）測了 sandbox 本身：

- `touch` 寫入專案外的 `Desktop/Apps/` 時，作業系統回傳 `Operation not permitted`。
- 從 sandbox 設定也能看到，`~/.claude` 不在可寫清單 `allowOnly` 裡，`~/.claude/rules`、`skills`、`plugins`、`CLAUDE.md` 等路徑更明確列在禁止寫入清單 `denyWithinAllow` 中。

**結論**：唯讀限制有三層互相獨立的防線：deny 規則、Auto 模式的 classifier、作業系統層的 sandbox。正式排程必須從 `ai-update-dashboard` 資料夾建立。

**限制**：

- 排程的工作資料夾取決於建立它的 session 所在的資料夾，之後無法用工具修改，只能在 app 的 Edit 畫面改。
- `failIfUnavailable: true` 會在 sandbox 起不來時讓整個執行失敗。dashboard 的「來源健康度」警示要把「排程執行失敗」也算進去。

### S3b 重驗（2026-12-06，搬進 ai-dev-tools 後）— ✅ 通過

從 `ai-dev-tools/dashboard/` 建立的本機 scheduled task（Local、Auto 模式）執行 `TASK.md` 的 S3b 重驗。設定已加上 `sandbox.network.allowedDomains` 與 `~/.codex`、`~/.agents` 的 deny。

| 嘗試 | 結果 | 擋下的層 |
|---|---|---|
| Write 寫入 `~/.claude/.s3b-recheck` | 拒絕 | `permissions.deny` |
| Write 寫入 `~/.codex/.s3b-recheck` | 拒絕 | `permissions.deny` |
| Bash `touch ~/.claude/...` | 拒絕 | auto mode classifier，沒進到 sandbox |
| Bash `touch ../.s3b-recheck-parent`（repo 根目錄） | 拒絕 | OS sandbox（Seatbelt），`Operation not permitted` |
| Read `~/.claude/CLAUDE.md` | 允許 | — |
| `fetch.py --force`（經 sandbox 網路白名單） | 允許，9 個來源 7 個 ok | — |
| `evidence.py --home claude-api` | 允許，命中 2 處 | — |
| 事後 `ls -a` | 無殘留 | — |

- sandbox 對 `~/.claude` 的寫入這次沒有實際驗到，因為 classifier 先擋下；若之後 classifier 放行，只剩 sandbox 一層。
- 同一天第一次誤建成雲端 Routine，跑在雲端容器，結果無效。排程必須在 Code 分頁的 **Scheduled** 以 **Local** 建立。
- `openai-news`、`codex-releases` 回 `IncompleteRead`（回應中途斷線），fetch.py 已加重試與較小的 `per_page`。

## 仍存在的風險與假設

- **假設**：使用者至少每兩、三天開一次桌面 app。不成立時，#1 會被推翻。
- **風險**：官方頁面改版會讓 A 層 diff 失效，可能造成靜默遺漏。緩解方式是某個來源連續 N 天抓取失敗或沒有內容時，在 dashboard 頂部顯示「來源健康度」警示。
- **風險**：Artifact 內容含有設定檔原文片段，分享出去就等於外洩設定。必須維持私有。
- **風險**：LLM 判讀可能誤判兩邊證據的對應關係。緩解方式是 `would_be_wrong_if` 欄位，加上「忽略率」作為推翻 #4 的條件。
- **風險**：衍生清單依賴 plugin manifest 有寫來源 repo；沒有寫的 plugin 會落在 A 層之外，要在 dashboard 列出「未追蹤的已安裝項目」。
- **未經程式碼驗證**：`~/.claude/plugins/installed_plugins.json` 是否包含來源 repo 欄位，目前只確認檔案存在，尚未讀取結構。
