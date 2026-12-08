# ADR 0006：維護協議納入本 repo，教訓區留在 home 端

- 狀態：已採用（2026-12-08，Tiny 於專案討論串選定）

## 背景

`~/.claude/harness/maintenance.md` 規範 session 如何修改 CLAUDE.md、skill 判準與 harness 設定，被 `surfaces/claude-code/CLAUDE.md` 的 `meta.maintenance-guide` 與路由表引用，canary P23 也驗「改全域規則前先讀它」。但它不在任何 repo，沒有版本可 diff，內容也停在 ADR 0002（複製部署）與 ADR 0003 修訂（skill 安裝方式）之前：仍要求原地改 home 端檔案並 `cp .bak`。

## 決策

- 協議本文放 `harness/maintenance.md`，由 `scripts/deploy.sh` 部署到 `~/.claude/harness/maintenance.md`（target id `claude-code-maintenance`），`--check`／`--pull` 同其他 copy 目標。
- 教訓區（原 §4 條目）搬到 home 端的 `~/.claude/harness/lessons.md`，不部署、不進版控。教訓常在其他專案的 session 中發生，要求每條都開本 repo 的 PR，會讓「收尾必寫」實際被跳過。畢業成規則時才走 PR。
- 本檔不列入 `surfaces.yaml`：它是按需讀取的參考文件，不是每輪載入的 surface；若列為 agentic／global surface，precheck 會要求所有同範圍 intent 都標在本檔。因此本檔行內不標 intent id，對應的 intent 只有 `meta.maintenance-guide`，由 CLAUDE.md 那一行承載。
- `harness/archive/`、`approved-baselines.jsonl` 仍在 home 端，未納入。

## 後果

- 第一次部署前，使用者要先把現有 §4 條目搬進 `lessons.md`，否則 deploy 會把含教訓的舊檔改名成 `*.bak-*`（不會遺失，但教訓會離開 active 位置）。
- 第一個 commit 是使用者貼上的原文，作為修訂 diff 的基線；與 home 端實際檔案是否逐字相同，需在 Mac 上 diff 確認。
- `deploy.sh --check` 在部署前會對 `claude-code-maintenance` 回報 DRIFT。
