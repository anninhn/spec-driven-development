# Spec-Driven Development

> Claude Code skills for the Spec-Driven Development workflow.

Three skills that bring structured, phase-based development to any project using Claude Code. No more vibe coding — spec first, implement second, validate before merging.

## Quick Start

```bash
# Install (one line)
curl -fsSL https://raw.githubusercontent.com/ninhnguyen/spec-driven-development/main/install.sh | sh
```

Then in any project, start SDD:

```
/sdd
```

## What You Get

Three skills installed to `~/.claude/skills/`:

| Skill | Trigger | What It Does |
|-------|---------|-------------|
| `/sdd` | "init SDD", "start a new project with SDD" | Interviews you, drafts a Constitution (mission, tech-stack, roadmap) and CLAUDE.md |
| `/feature-spec` | "feature spec", "start the next feature" | Reads the roadmap, creates a branch, interviews you, writes a spec (requirements, plan, validation) |
| `/changelog` | "update changelog", "generate changelog" | Generates or updates CHANGELOG.md from git commit history |

## The Workflow

```
/sdd                              ← once per project
  │
  ├── Creates constitution/
  │     ├── mission.md            (why: vision, personas, scope, metrics)
  │     ├── tech-stack.md         (how: system design, API, data model)
  │     └── roadmap.md            (when: phased plan, 4-6 phases)
  │
  ├── Creates specs/_template/    (templates for feature specs)
  │
  └── Creates CLAUDE.md           (agent entry point)
        │
        ▼
/feature-spec                     ← once per phase
  │
  ├── Reads constitution/ for context
  ├── Creates branch: phase-N-slug
  ├── Interviews you (3 questions)
  └── Creates specs/YYYY-MM-DD-slug/
        ├── requirements.md       (scope, decisions, stakeholder notes)
        ├── plan.md               (numbered tasks in groups)
        └── validation.md         (definition of done)
              │
              ▼
        Implement from plan.md
        Validate against validation.md
              │
              ▼
/changelog                        ← before merge
  │
  └── Updates CHANGELOG.md from git history
```

## Usage

### Starting a New Project

```bash
mkdir my-project && cd my-project
git init
```

Then in Claude Code:

```
/sdd
```

Answer 4 questions (the idea, the users, the stack, anything else). Review the generated Constitution files and iterate until satisfied.

### Starting a Feature Phase

```
/feature-spec
```

Reads the roadmap, finds the next phase, creates a branch, asks 3 questions (scope, decisions, context), and writes a dated spec directory.

### Before Merging

```
/changelog
```

Generates or updates `CHANGELOG.md` from git history. Review and commit with your merge.

## File Structure (What /sdd Creates)

```
your-project/
├── CLAUDE.md                     # Agent entry point — read by Claude Code
├── constitution/
│   ├── mission.md                # Why: vision, motivation, personas, scope
│   ├── tech-stack.md             # How: system design, pipeline, API, data model
│   └── roadmap.md                # When: phased plan with replanning log
└── specs/
    ├── _template/                # Templates (requirements, plan, validation)
    └── 2026-01-15-setup/
        ├── requirements.md
        ├── plan.md
        └── validation.md
```

## Uninstall

```bash
curl -fsSL https://raw.githubusercontent.com/ninhnguyen/spec-driven-development/main/uninstall.sh | sh
```

Removes the three skills from `~/.claude/skills/`. Your projects' `CLAUDE.md` and `constitution/` files are untouched.

## Manual Install

```bash
git clone https://github.com/ninhnguyen/spec-driven-development.git
cd spec-driven-development
./install.sh
```

## Updating

Re-run the install command. Skills are overwritten with the latest version:

```bash
curl -fsSL https://raw.githubusercontent.com/ninhnguyen/spec-driven-development/main/install.sh | sh
```

## Requirements

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) (CLI or IDE extension)
- Python 3 (for the `/changelog` skill — pre-installed on macOS and most Linux)
- Git

## License

MIT
