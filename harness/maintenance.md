# 維護協議（maintenance.md）

> 本檔由 ai-dev-tools repo 的 `harness/maintenance.md` 管理，由 `scripts/deploy.sh` 部署到 `~/.claude/harness/maintenance.md`；
> 直接修改會被視為 drift。教訓區在同目錄的 `lessons.md`，不部署、可原地 append。

本協議規範未來 session（任何模型）如何更新 CLAUDE.md、skill 判準、agent 定義與 harness 設定。
原則：**制度可以演化，但不能在單一 session 內被悄悄推翻。**

## §0 規則來源

| 對象 | 來源 | 改法 |
|---|---|---|
| 全域 CLAUDE.md、本檔 | ai-dev-tools：`surfaces/claude-code/CLAUDE.md`、`harness/maintenance.md` | 在 repo 開 PR（CLAUDE.md 規則依該 repo 的 CLAUDE.md 同步 `intents.yaml`）；merge 後由使用者執行 `scripts/deploy.sh` |
| skill（judgment、grill-me-to-adr、tiny-mode、dispatch、setup-ai-dev 等） | tiny-agents-skills `develop` | 依該 repo `AGENTS.md` 的工作單與測試流程開 PR；安裝方式見 ai-dev-tools ADR 0003 |
| 模型配置 `~/.claude/rules/ai-dev-models.md` | `/setup-ai-dev` | 重跑 `/setup-ai-dev`，不手改 |
| 未版控檔：`lessons.md`、`approved-baselines.jsonl`、`~/.claude/settings.json`、`~/.claude/agents/`、其他 `~/.claude/rules/` | home 端 | 原地改，走 §1 |

home 端的 `~/.claude/CLAUDE.md`、本檔與 `~/.claude/skills/synced/` 下的 skill 不原地改：前兩者下次部署會被覆寫，synced 版是 claude.ai 同步下來的唯讀副本。
不在上述 repo 內工作的 session 不自行開 PR：把提案（檔案、節次、建議文字）交給使用者，教訓照 §3 寫進 `lessons.md`。

## §1 改檔前的不變程序

1. 基線：受版控的檔案以 commit／PR 為基線，不另做備份（`deploy.sh` 寫入 home 端前也會把有差異的舊檔備份成 `*.bak-<timestamp>-<pid>`）。
   未版控檔案先 `cp {檔案} {檔案}.bak.$(date +%Y%m%d)`；同日重複修改不必重複備份。
2. 改完後 read-back：重讀檔案確認修改落地、沒有誤刪相鄰內容。
3. 對使用者回報：改了哪個檔、哪一節、為什麼（一到三行）；受版控的修改附 PR 連結。

## §2 權限分級

**可以自行改（改完回報即可）**：

- 在 `lessons.md` 教訓區**新增**條目（append-only）
- 修正錯字、失效路徑、與 `/model` `/effort` 選單不符的型號名（`ai-dev-models.md` 的型號一律重跑 `/setup-ai-dev` 更新）
- 在 skill 的 `references/` **新增**模板；在既有規則下**補充**範例（不改判準本身）

受版控檔案的「自行改」指可自行開 PR；merge 仍由使用者決定。

**必須先問使用者、取得明確同意才能改**：

- CLAUDE.md 的任何規則條目（增、刪、改），以及章節結構的增刪；
  ai-dev-tools `intents.yaml` 的 `goal`、`kinds`、`scopes`、`skip` 視同規則
- skill 的 `description` 與行為判準——含 `dispatch` 的升降級門檻與重試上限、
  `judgment` 的任何判準（含放寬驗收條件）
- agent 的 `tools`、`disallowedTools`、`model`、`effort`、`permissionMode`、`isolation`
- 會改變派工能力的環境變數（例如 `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`）
- skill 的安裝來源與方式（claude.ai 上傳、`npx skills`、`--copy`、`deps.yaml`）
- **刪除或退役**任何既有規則、模板或 skill

判斷不了屬於哪級 → 當作需要先問。

## §3 踩坑後教訓怎麼寫

觸發時機：任務中發生「規則沒擋住的錯誤」或「規則本身造成的錯誤」時，收尾階段必寫。
寫入位置：先進 `~/.claude/harness/lessons.md`（§4）；若教訓已清楚到可以直接變成規則，
同時提案修改對應規則檔（依 §2 權限）。

格式（一條 ≤5 行）：

```
- [YYYY-MM-DD] 情境：{一句話}
  錯誤：{發生什麼}
  原因：{哪條規則缺位或誤導}
  處置：{已改哪檔哪節 / 或「待使用者核准」}
```

**教訓必須指向規則修訂**。只記「下次小心」的日記式條目沒有作用，禁止。

## §3.1 退役條款（規則搬家時的收尾）

本條同時涵蓋兩個方向：規則**搬進** skill，以及 skill／plugin 被**移除**。
後者要反向清理：移除任何 skill、plugin 或 agent 時，同一次變更內必須掃過 active
configuration（含 CLAUDE.md 路由表、其他 skill 的 `references/`），刪掉指向它的引用。
留著的引用不會報錯，只會每輪誤導模型。

規則從本機檔案搬進 skill（或任何形式的取代）時，**舊檔必須在同一次變更內退役**：
搬進 `harness/archive/<MIGRATION_ID>/`，或原地改成一行指標。
不得讓被取代的舊檔留在 active configuration——否則 CLAUDE.md 會指向過時分身，兩份判準分叉。

受版控內容（ai-dev-tools、tiny-agents-skills 內的規則、skill、probe）退役時，在同一個 PR 內刪除或改成指標，
並清掉 `intents.yaml`、`deps.yaml`、`canary/probes.yaml`、`rationale/` 與 CLAUDE.md 路由表中的引用；
git 歷史即封存，不另建 `harness/archive`。tiny-agents-skills 的 `main` 同步依其 `AGENTS.md`。
`harness/archive/` 與下一段的 manifest 規則只適用未版控檔。

退役時，**教訓與規則文字一律用描述性名稱**（例如「legacy judgment 規則檔」），
**完整歷史路徑只寫進 `archive/<MIGRATION_ID>/manifest.json`**。
理由：失效引用掃描要求 active configuration 對舊路徑零匹配，規則自己寫出舊路徑會讓自己的驗收失敗。

## §4 教訓區

教訓區在 `~/.claude/harness/lessons.md`，不部署、不進版控，任何 session 可原地 append；
`archive/` 指標相對於 `~/.claude/harness/`。

**新增時 append-only**：不得改寫或刪除既有條目。
**畢業後經核准可封存**：教訓一旦寫進正式規則（規則是教訓的畢業形式），
可將全文搬進 archive，active 區每條保留一行索引——日期、情境、畢業到哪條規則、archive 指標。
逐條索引不得合併成單一行，否則追蹤不到教訓與規則的對應關係。
尚未畢業的教訓保留全文。封存屬「刪除既有規則」以外的獨立動作，仍需使用者核准。

## §5 精簡門檻

任一條件成立時，開一個「精簡任務」：

- 教訓區超過 20 條
- 任一 home 端未版控的規則檔超過 150 行。skill 的 `SKILL.md` 與 `references/` 的尺寸由 tiny-agents-skills 管理，不在此觸發
- CLAUDE.md 的行數（一律以 `wc -l` 量測 ai-dev-tools 的 `surfaces/claude-code/CLAUDE.md`；部署版只去掉行尾註解，行數相同）：
  **尚無核准基線時**，超過 `surfaces.yaml` 中 `claude-code-global` 的 `limit`（2026-12-08 為 200 行，官方建議值）；
  **已有核准基線時**，較 `harness/approved-baselines.jsonl` 最新一筆增加超過 20%。
  基線由 `harness/approved-baselines.jsonl` 維護（append-only，不覆寫舊紀錄，
  每筆含 path / sha256 / source_lines / measurement / approved_at；path 記 repo 路徑與 commit）。
  migration manifest 只記錄當次 migration，不承擔全域狀態。
  兩者擇一適用，不是 OR——否則基線一旦核准到上限以上，絕對值那條會永久成立、每次重複觸發。

**門檻只觸發檢查，不直接代表超標，也不構成「必須刪減」。**
硬性行數上限會逼出為了達標而破壞規則的精簡——CLAUDE.md 的多數內容必須每輪生效，
下沉到條件載入的 skill 等於失效。觸發後跑的是這份檢查，結論可以是「維持現狀」：

1. 每條規則是否**必須每輪生效**？不需要的才有下沉空間。
2. 是否與 skill 或 reference 重複？重複的以單一源頭為準，另一處改為指標。
3. 是否有失效路由（指向已移除的 skill、plugin、檔案）？
4. 條件型細節是否可下沉到被引用的檔案而不失效？
5. 新增頂層章節時，先確認無法併入既有章節。

精簡的做法：合併重複、把已畢業的教訓依 §4 封存（保留逐條索引）、
把可條件載入的細節下沉到被引用的檔案。**不為了壓行數而拆散完整主題。**
執行精簡前先自我對照：本次精簡是不是正在把規則刪到弱模型記不住？那是退化不是精簡。
精簡屬於「刪除既有規則」，**整批修改需使用者核准後才生效**。

核准前必須留下**可識別且可重現的基線**供 diff：git revision，或
archive snapshot（須同時記錄路徑與內容 hash，例如寫進該次 migration 的 `manifest.json`）。
`{檔案}.proposed.md` 只是其中一種實作方式，不是唯一形式。
**「某處存在一個舊檔」不算基線**——沒有記錄路徑與 hash 就無法確認它對應哪一版。
