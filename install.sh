#!/usr/bin/env bash
# Symlink portable skills and supporting folders from this repository into the
# global skill directories used by Codex/Pi/OpenCode (~/.agents/skills),
# Claude Code (~/.claude/skills), and Antigravity (~/.gemini/config/skills).
#
# Usage:
#   ./install.sh             link skills and supporting folders
#   ./install.sh --uninstall remove links pointing into this repository
set -euo pipefail

repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
skill_dirs=(
  "$HOME/.agents/skills"
  "$HOME/.claude/skills"
  "$HOME/.gemini/config/skills"
)
support_dirs=(corrections authoring review)
failed=0

link_one() {
  local src=$1 dst=$2
  if [[ -L $dst && $(readlink "$dst") == "$src" ]]; then
    return 0
  fi
  if [[ -e $dst || -L $dst ]]; then
    echo "not linked, something else is there: $dst" >&2
    failed=1
    return 0
  fi
  mkdir -p "$(dirname "$dst")"
  ln -s "$src" "$dst"
}

if [[ ${1:-} == --uninstall ]]; then
  for dir in "${skill_dirs[@]}"; do
    [[ -d $dir ]] || continue
    for link in "$dir"/*; do
      [[ -L $link ]] || continue
      [[ $(readlink "$link") == "$repo/skills/"* ]] && rm "$link"
    done
  done
  for name in "${support_dirs[@]}"; do
    link=$HOME/.agents/$name
    [[ -L $link && $(readlink "$link") == "$repo/$name" ]] && rm "$link"
  done
  exit 0
fi

if [[ $# -gt 0 ]]; then
  echo "Usage: $0 [--uninstall]" >&2
  exit 2
fi

for dir in "${skill_dirs[@]}"; do
  mkdir -p "$dir"
  for link in "$dir"/*; do
    [[ -L $link ]] || continue
    target=$(readlink "$link")
    [[ $target == "$repo/skills/"* ]] || continue
    [[ -f $target/SKILL.md ]] || rm "$link"
  done
  for skill in "$repo"/skills/*; do
    [[ -f $skill/SKILL.md ]] || continue
    link_one "$skill" "$dir/${skill##*/}"
  done
done

for name in "${support_dirs[@]}"; do
  [[ -d $repo/$name ]] || continue
  link_one "$repo/$name" "$HOME/.agents/$name"
done

exit "$failed"
