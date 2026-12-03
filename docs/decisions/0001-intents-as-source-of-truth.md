# ADR 0001：intents.yaml 為來源，各平台檔手寫並標 intent id

- 狀態：已採用（2026-12-02）
- 來源：[決策帳本 #1](ai-platform-rules-grill.md#1-intents-與平台檔的關係--需-adr)

## 背景

本 repo 要為 Claude.ai、Claude Code（global／repo）、Codex（global／repo，ChatGPT 共用 global）維護規範。兩個需求互相拉扯：

- 模型特性不同，同一條規範用同一句話寫，在不同平台上效果不同，所以措辭要能各自調整。
- 規範內容更新後，要能檢查哪個平台漏改。

## 決策

- `intents.yaml` 是單一來源，每個 intent 只寫平台中立的 `goal`，加上適用的 `kinds` 與 `scopes`。
- 各平台檔手寫措辭，每條規則在行尾標 `<!-- intent-id -->`。
- 某平台不適用的 intent 寫進該 intent 的 `skip`，並附理由。
- 修改任一平台檔或 repo 自用的 `CLAUDE.md`、`AGENTS.md` 時，同一次變更內同步 `intents.yaml`（repo 規則 `repo.intent-id-sync`）。

## 後果

- 漏同步可以用 id 比對檢查：某 intent 適用於某 surface，但該 surface 的檔案裡找不到這個 id，就是漏項。目前靠人工比對，自動檢查留到測試階段。
- 平台檔多了行尾 HTML 註解，兩個 agentic 平台都會把它載入 context（2026-12-02 查證）：
  - Claude Code 只去掉 block-level 的 HTML 註解（https://code.claude.com/docs/en/memory）。行尾註解會被載入，本 repo 的 `CLAUDE.md` 在 session 中原樣出現可以佐證。
  - Codex 讀取 `~/.codex/AGENTS.md` 後只做 `trim()` 就注入，沒有去掉註解的邏輯（openai/codex `codex-rs/codex-home/src/instructions/mod.rs`，commit `1df7f6d42b`）。
  - 註解約佔全域檔大小的 14–19%（各約 1.4 KB）。
  因此全域檔在部署時去掉註解（見 ADR 0002），repo 內只保留給人看的版本。repo 自用的 `CLAUDE.md`、`AGENTS.md` 直接被讀取，無法在部署時處理；它們各只有 7 條註解，維持現狀。
- 新增規則的成本變高：要先在 `intents.yaml` 定 id，再逐平台手寫。

## 否決的方案

- **script 從 intents 自動產生平台檔**：各平台措辭會被迫相同，和「措辭要能各自調整」衝突；generator 也趕不上第一階段一小時的時間盒。
- **不維護 intents，直接手寫三份**：沒有比對基準，舊版的同步問題會回來。

## 推翻條件

- 平台檔之間的措辭差異趨近於零：這時自動產生的成本低於手寫。
- 人工 id 比對持續漏同步：這時要先補自動檢查，仍漏就重新評估。
