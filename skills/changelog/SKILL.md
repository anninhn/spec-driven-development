---
name: changelog
description: Maintains CHANGELOG.md in the current project using git commit history. Trigger on /changelog, "update changelog", "generate changelog", or before merging a branch. Creates CHANGELOG.md from scratch if missing; otherwise appends only new commits.
---

# Changelog Skill

## Pre-flight Check

1. Verify we're in a git repo (`git status`).
   - If not: "Not a git repository. Run from the project root."
2. Check if `CHANGELOG.md` exists — determines create vs update mode.

## Step 1 — Run the Script

```bash
python3 ~/.claude/skills/changelog/scripts/changelog.py
```

The script handles both cases:
- **No CHANGELOG.md**: reads full git history, creates the file
- **CHANGELOG.md exists**: finds newest date heading, appends only newer commits

## Step 2 — Review the Output

Read the generated/updated `CHANGELOG.md` and check:
- Dates are correct and newest-first
- Commit subjects are readable (clean up auto-generated wording if needed)
- No duplicate entries

If any bullets need cleanup, edit them directly.

## Step 3 — Inform the User

> CHANGELOG.md updated with [N] new commits. Review and commit with your merge.

## Format

```markdown
# Changelog

## 2026-04-18

- Add deck CRUD with SQLite migration
- Add card management within decks

## 2026-04-17

- Initialize SDD Constitution
- Scaffold Next.js with home page
```

- One `# Changelog` title
- Date headings as `## YYYY-MM-DD`, newest first
- One bullet per commit
