#!/usr/bin/env bash
# 部署全域規範檔（決策 #2：symlink）。由使用者自行執行，不由 agent 執行。
#   scripts/link.sh            備份現有檔案後建立 symlink
#   scripts/link.sh --check    只檢查 symlink 狀態（含 spike S1：ChatGPT 同步後是否仍為 symlink）
#   scripts/link.sh --claude-ai  把去掉 intent 註解的 Claude.ai preferences 印到 stdout，供手動貼上
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
STAMP="$(date +%Y%m%dT%H%M%S)"

LINKS=(
  "$REPO/surfaces/claude-code/CLAUDE.md|$HOME/.claude/CLAUDE.md"
  "$REPO/surfaces/codex/AGENTS.md|$HOME/.codex/AGENTS.md"
)

check() {
  local status=0
  for pair in "${LINKS[@]}"; do
    local src="${pair%%|*}" dst="${pair##*|}"
    if [[ -L "$dst" && "$(readlink "$dst")" == "$src" ]]; then
      echo "ok      $dst -> $src"
    elif [[ -e "$dst" ]]; then
      echo "DRIFT   $dst is not a symlink to the repo"
      status=1
    else
      echo "MISSING $dst"
      status=1
    fi
  done
  return $status
}

link() {
  for pair in "${LINKS[@]}"; do
    local src="${pair%%|*}" dst="${pair##*|}"
    if [[ -L "$dst" && "$(readlink "$dst")" == "$src" ]]; then
      echo "skip    $dst (already linked)"
      continue
    fi
    if [[ -e "$dst" || -L "$dst" ]]; then
      mv "$dst" "$dst.bak-$STAMP"
      echo "backup  $dst -> $dst.bak-$STAMP"
    fi
    mkdir -p "$(dirname "$dst")"
    ln -s "$src" "$dst"
    echo "linked  $dst -> $src"
  done
}

case "${1:-}" in
  --check) check ;;
  --claude-ai) sed -E 's/ *<!-- [a-z0-9.-]+ -->//' "$REPO/surfaces/claude-ai/preferences.md" ;;
  "") link; echo; check ;;
  *) echo "usage: $0 [--check|--claude-ai]" >&2; exit 2 ;;
esac
