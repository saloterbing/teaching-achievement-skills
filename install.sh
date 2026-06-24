#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST="${1:-${CODEX_HOME:-$HOME/.codex}/skills}"

mkdir -p "$DEST"

for skill in vocational-accounting-award-writer teaching-achievement-diagram-designer; do
  source_dir="$ROOT/skills/$skill"
  target_dir="$DEST/$skill"
  if [[ -e "$target_dir" ]]; then
    backup="${target_dir}.backup.$(date +%Y%m%d%H%M%S)"
    mv "$target_dir" "$backup"
    printf 'Backed up %s to %s\n' "$target_dir" "$backup"
  fi
  cp -R "$source_dir" "$target_dir"
  printf 'Installed %s\n' "$target_dir"
done

printf 'Installation complete. Package version: %s\n' "$(tr -d '[:space:]' < "$ROOT/VERSION")"
