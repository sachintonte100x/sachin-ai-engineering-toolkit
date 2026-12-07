#!/usr/bin/env sh
# Copy one or more st- skills (or all) into your personal Claude Code skills folder.
#   ./install/install-skill.sh st-technical-seo-audit st-aeo-geo
#   ./install/install-skill.sh --all
#   ./install/install-skill.sh --project st-wordpress-engineering   # into ./.claude/skills of the current project
set -eu

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$REPO_DIR/plugins/st-ai-toolkit/skills"
DEST="${HOME}/.claude/skills"

if [ "${1:-}" = "--project" ]; then
  DEST="$(pwd)/.claude/skills"
  shift
fi

if [ "$#" -eq 0 ]; then
  echo "Usage: $0 [--project] <skill-name>... | --all"
  echo "Available skills:"
  ls "$SRC"
  exit 1
fi

if [ "$1" = "--all" ]; then
  set -- $(ls "$SRC")
fi

mkdir -p "$DEST"
for name in "$@"; do
  if [ ! -f "$SRC/$name/SKILL.md" ]; then
    echo "Skill not found: $name" >&2
    exit 1
  fi
  if [ -e "$DEST/$name" ]; then
    echo "Updating $DEST/$name (previous copy saved as $name.bak)"
    rm -rf "$DEST/$name.bak"
    mv "$DEST/$name" "$DEST/$name.bak"
  fi
  cp -R "$SRC/$name" "$DEST/$name"
  echo "Installed $name -> $DEST/$name"
done
echo "Done. Restart Claude Code (or run /skills) to see the skills."
