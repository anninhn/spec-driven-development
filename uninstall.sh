#!/usr/bin/env bash
# uninstall.sh — Remove SDD skills from Claude Code
set -e

SKILLS_DIR="$HOME/.claude/skills"

echo "Removing SDD skills..."
echo ""

for skill in sdd feature-spec changelog; do
  if [ -d "$SKILLS_DIR/$skill" ]; then
    rm -rf "$SKILLS_DIR/$skill"
    echo "  Removed $skill"
  else
    echo "  $skill not found (skipped)"
  fi
done

echo ""
echo "Done. SDD skills removed."
echo "Your projects' CLAUDE.md and constitution/ files are untouched."
