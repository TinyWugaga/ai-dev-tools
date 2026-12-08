#!/usr/bin/env bash
# 部署全域規範檔與 Claude Code 維護協議（ADR 0002、0006：從 git ref 複製）。由使用者自行執行，不由 agent 執行。
# 內容取自 $DEPLOY_REF（預設 main）的 commit，不讀 working tree，所以切 branch 或改到一半都不影響部署結果。
# 寫入 home 端前會去掉行尾的 intent 註解：Claude Code 與 Codex 都會把行尾註解載入 context（ADR 0001）。
#   scripts/deploy.sh               有差異的檔案先備份成 *.bak-<timestamp>-<pid>，再寫入 ref 版本（去掉註解）
#   scripts/deploy.sh --check       比對 home 端與 ref 版本（去掉註解）：ok / DRIFT / MISSING，有異常 exit 1
#   scripts/deploy.sh --pull <id>   把 home 端檔案拉回 repo working tree，沒改過的行自動補回 intent id，之後走 PR
#   scripts/deploy.sh --claude-ai   印出 ref 版本去掉 intent 註解的 Claude.ai preferences，供手動貼上
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REF="${DEPLOY_REF:-main}"
STAMP="$(date +%Y%m%dT%H%M%S)-$$"

TARGETS=(
  "claude-code-global|surfaces/claude-code/CLAUDE.md|$HOME/.claude/CLAUDE.md"
  "codex-global|surfaces/codex/AGENTS.md|$HOME/.codex/AGENTS.md"
  "claude-code-maintenance|harness/maintenance.md|$HOME/.claude/harness/maintenance.md"
)

show() { git -C "$REPO" show "$REF:$1"; }

strip() { sed -E 's/ *<!-- [a-z0-9.-]+ -->$//'; }

render() { show "$1" | strip; }

# 依 ref 版本建「去掉註解的行 → 原始行」對照，替 home 端的行補回 intent id。
# 對不到的行（被改過或新增）原樣保留，數量印到 stderr。
reannotate() {
  awk '
    function bare(s) { sub(/ *<!-- [a-z0-9.-]+ -->$/, "", s); return s }
    FNR == NR {
      k = bare($0)
      if (k in map && map[k] != $0) ambiguous[k] = 1
      map[k] = $0
      next
    }
    {
      if (($0 in map) && !($0 in ambiguous)) print map[$0]
      else { print; if ($0 != "" && $0 !~ /<!--/) changed++ }
    }
    END { printf "%d\n", changed + 0 > "/dev/stderr" }
  ' <(show "$1") "$2"
}

preflight() {
  git -C "$REPO" rev-parse --verify -q "$REF^{commit}" >/dev/null || { echo "error   ref '$REF' not found" >&2; exit 1; }
  local entry id src dst
  for entry in "${TARGETS[@]}"; do
    IFS='|' read -r id src dst <<<"$entry"
    git -C "$REPO" cat-file -e "$REF:$src" 2>/dev/null || { echo "error   $REF:$src not found" >&2; exit 1; }
  done
}

# ChatGPT 同步回 ~/.codex/AGENTS.md 時會去掉檔尾換行，比對時兩邊都補齊檔尾換行。
matches() {
  [[ -f "$2" && ! -L "$2" ]] && cmp -s <(render "$1" | awk 1) <(awk 1 "$2")
}

check() {
  local status=0
  echo "ref     $REF ($(git -C "$REPO" rev-parse --short "$REF"))"
  for entry in "${TARGETS[@]}"; do
    IFS='|' read -r id src dst <<<"$entry"
    if matches "$src" "$dst"; then
      echo "ok      $id  $dst"
    elif [[ -e "$dst" || -L "$dst" ]]; then
      echo "DRIFT   $id  $dst differs from $REF:$src"
      status=1
    else
      echo "MISSING $id  $dst"
      status=1
    fi
  done
  return $status
}

deploy() {
  for entry in "${TARGETS[@]}"; do
    IFS='|' read -r id src dst <<<"$entry"
    if matches "$src" "$dst"; then
      echo "skip    $id  (up to date)"
      continue
    fi
    mkdir -p "$(dirname "$dst")"
    render "$src" >"$dst.tmp-$STAMP"
    if [[ -e "$dst" || -L "$dst" ]]; then
      mv "$dst" "$dst.bak-$STAMP"
      echo "backup  $dst -> $dst.bak-$STAMP"
    fi
    mv "$dst.tmp-$STAMP" "$dst"
    echo "wrote   $id  $dst"
  done
}

pull() {
  local want="${1:-}" entry id src dst
  for entry in "${TARGETS[@]}"; do
    IFS='|' read -r id src dst <<<"$entry"
    [[ "$id" == "$want" ]] || continue
    [[ -f "$dst" ]] || { echo "missing $dst" >&2; exit 1; }
    if ! git -C "$REPO" diff --quiet HEAD -- "$src"; then
      echo "refuse  $src has uncommitted changes" >&2
      exit 1
    fi
    if ! git -C "$REPO" diff --quiet "$REF" HEAD -- "$src"; then
      echo "refuse  HEAD:$src differs from $REF:$src; branch off $REF first" >&2
      exit 1
    fi
    local changed
    changed="$(reannotate "$src" "$dst" 2>&1 >"$REPO/$src.pull-$STAMP")"
    mv "$REPO/$src.pull-$STAMP" "$REPO/$src"
    echo "pulled  $dst -> $src"
    echo "review  $changed changed line(s) without intent id; add <!-- intent-id --> and sync intents.yaml"
    git -C "$REPO" diff --stat -- "$src"
    return 0
  done
  echo "usage: $0 --pull <claude-code-global|codex-global|claude-code-maintenance>" >&2
  exit 2
}

case "${1:-}" in
  --check|--claude-ai|--pull|"") preflight ;;
esac

case "${1:-}" in
  --check) check ;;
  --pull) pull "${2:-}" ;;
  --claude-ai) render surfaces/claude-ai/preferences.md ;;
  "") deploy; echo; check ;;
  *) echo "usage: $0 [--check|--pull <id>|--claude-ai]" >&2; exit 2 ;;
esac
