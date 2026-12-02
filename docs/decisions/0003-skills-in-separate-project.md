# ADR 0003：skill 在獨立專案開發，本 repo 以 deps.yaml 定契約

- 狀態：已採用（2026-12-02）
- 來源：[決策帳本 #3](ai-platform-rules-grill.md#3-skills-歸屬--需-adr)；相關決策 #4（dispatch-models）、#6（dispatch 職責）

## 背景

規範會把細則交給 skill：例如「宣告完成前套用 `judgment`」、「派 subagent 前套用 `dispatch`」。這些自寫 skill（judgment、dispatch、grill-me、init-mode）有自己的 eval 與發布節奏，也會被其他專案使用。

## 決策

- 自寫 skill 的原始碼放在獨立的 skill 專案，不放進本 repo（repo 規則 `repo.no-skill-source`）。
- 本 repo 的規則只用裸名稱引用 skill，不寫死 namespace 前綴，只引用實際安裝的 skill。
- `deps.yaml` 記錄規則依賴的 skill：名稱、`used_by`（哪些 surface）、`intents`（哪些規則引用它）、`source`、`min_version`。只列規則實際引用的 skill；grill-me 由使用者手動呼叫，規則沒有引用，所以不列。
- skill 缺席時規則不失效：平台檔寫明替代做法（intent `trigger.skill-absent-fallback`）。
- 安裝位置以 `~/.agents/skills/<name>` 為準，Claude Code 端由 `~/.claude/skills/<name>` symlink 過去。
- `dispatch-models` 由 skill 專案擁有，放在 `~/.claude/rules/dispatch-models.md`，本 repo 不追蹤（決策 #4）。

## 後果

- skill 改名或改觸發條件時，本 repo 的路由會失效，而且不會報錯。要靠「引用的 skill 未安裝就報錯」的檢查擋住；這個檢查尚未實作，排在下一階段。
- `deps.yaml` 的 `source` 與 `min_version` 目前都是待填：skill 專案 repo 還沒建立。
- 本 repo 與 skill 專案之間沒有自動版本對齊。skill 專案發布不相容的變更時，需要手動更新本 repo 的路由描述。

## 否決的方案

- **把 skill 搬進本 repo 的 `skills/`**：版本一定一致，但 skill 開發會被綁進規範 repo，其他專案也不好重用。

## 推翻條件

- skill 改名或改觸發條件，連續造成路由失效，而 `deps.yaml` 的檢查沒有擋住。
