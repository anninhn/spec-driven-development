#!/usr/bin/env bash
# install.sh — Install SDD skills for Claude Code
# Usage: curl -fsSL https://raw.githubusercontent.com/<USER>/spec-driven-development/main/install.sh | sh
set -e

REPO_BASE="https://raw.githubusercontent.com/ninhnguyen/spec-driven-development/main"
SKILLS_DIR="$HOME/.claude/skills"

install_skill() {
  local label=$1
  local src=$2
  local dest=$3

  if [ -f "$dest" ]; then
    echo "  Updating $label"
  else
    echo "  Installing $label"
  fi

  curl -fsSL "$REPO_BASE/$src" -o "$dest"
}

echo "Installing SDD skills for Claude Code..."
echo ""

mkdir -p "$SKILLS_DIR/sdd"
mkdir -p "$SKILLS_DIR/feature-spec"
mkdir -p "$SKILLS_DIR/changelog/scripts"

install_skill "sdd"            "skills/sdd/SKILL.md"                   "$SKILLS_DIR/sdd/SKILL.md"
install_skill "feature-spec"   "skills/feature-spec/SKILL.md"          "$SKILLS_DIR/feature-spec/SKILL.md"
install_skill "changelog"      "skills/changelog/SKILL.md"             "$SKILLS_DIR/changelog/SKILL.md"
install_skill "changelog.py"   "skills/changelog/scripts/changelog.py" "$SKILLS_DIR/changelog/scripts/changelog.py"

echo ""
echo "Done. Three skills installed:"
echo "  /sdd          — Initialize SDD in a project"
echo "  /feature-spec — Start a feature phase"
echo "  /changelog    — Generate/update CHANGELOG.md"
echo ""
echo "Open a new Claude Code conversation to use them."
