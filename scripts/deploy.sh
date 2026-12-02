#!/usr/bin/env bash
# 部署全域規範檔（ADR 0002：從 git ref 複製）。由使用者自行執行，不由 agent 執行。
# 內容取自 $DEPLOY_REF（預設 main）的 commit，不讀 working tree，所以切 branch 或改到一半都不影響部署結果。
#   scripts/deploy.sh               有差異的檔案先備份成 *.bak-<timestamp>，再寫入 ref 版本
#   scripts/deploy.sh --check       比對 home 端與 ref 版本：ok / DRIFT / MISSING，有異常 exit 1
#   scripts/deploy.sh --pull <id>   把 home 端檔案複製回 repo working tree（例如 ChatGPT 改過 codex-global），之後走 PR
#   scripts/deploy.sh --claude-ai   印出 ref 版本去掉 intent 註解的 Claude.ai preferences，供手動貼上
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REF="${DEPLOY_REF:-main}"
STAMP="$(date +%Y%m%dT%H%M%S)-$$"

TARGETS=(
  "claude-code-global|surfaces/claude-code/CLAUDE.md|$HOME/.claude/CLAUDE.md"
  "codex-global|surfaces/codex/AGENTS.md|$HOME/.codex/AGENTS.md"
)

show() { git -C "$REPO" show "$REF:$1"; }

preflight() {
  git -C "$REPO" rev-parse --verify -q "$REF^{commit}" >/dev/null || { echo "error   ref '$REF' not found" >&2; exit 1; }
  local entry id src dst
  for entry in "${TARGETS[@]}"; do
    IFS='|' read -r id src dst <<<"$entry"
    git -C "$REPO" cat-file -e "$REF:$src" 2>/dev/null || { echo "error   $REF:$src not found" >&2; exit 1; }
  done
}

matches() {
  [[ -f "$2" && ! -L "$2" ]] && show "$1" | cmp -s - "$2"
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
    show "$src" >"$dst.tmp-$STAMP"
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
    cp "$dst" "$REPO/$src"
    echo "pulled  $dst -> $src"
    git -C "$REPO" diff --stat -- "$src"
    return 0
  done
  echo "usage: $0 --pull <claude-code-global|codex-global>" >&2
  exit 2
}

case "${1:-}" in
  --check|--claude-ai|"") preflight ;;
esac

case "${1:-}" in
  --check) check ;;
  --pull) pull "${2:-}" ;;
  --claude-ai) show surfaces/claude-ai/preferences.md | sed -E 's/ *<!-- [a-z0-9.-]+ -->//' ;;
  "") deploy; echo; check ;;
  *) echo "usage: $0 [--check|--pull <id>|--claude-ai]" >&2; exit 2 ;;
esac
