---
name: feature-spec
description: Starts a new feature phase in an SDD project. Reads constitution/roadmap.md, creates a git branch, interviews the user, and writes a dated spec directory (requirements.md, plan.md, validation.md) under specs/. Trigger on "feature spec", "next phase", "start the next feature", or /feature-spec.
---

# Feature Spec

## Pre-flight Check

1. Verify this is an SDD project: `constitution/roadmap.md` must exist.
   - If not found: tell the user "No SDD Constitution found. Run `/sdd` first to initialize."
2. Verify we're in a git repo. If not: `git init`.

## Step 1 — Find the Next Phase

Read `constitution/roadmap.md`. The next phase is the first section whose bullets are all incomplete (not yet implemented). Note:
- Phase number
- Phase name (derive a kebab-case slug from it)

## Step 2 — Create the Branch

```bash
git checkout -b phase-N-<slug>
```

Example: Phase 2 "Deck & Card CRUD" → `phase-2-deck-card-crud`

## Step 3 — Read Guidance Files

Read these files before interviewing the user:
- `constitution/mission.md` — for personas, motivation, scope boundaries
- `constitution/tech-stack.md` — for tech choices, conventions, constraints

## Step 4 — Interview the User

Use `AskUserQuestion` with exactly **3 questions in one call**:

| Header | Question |
|--------|----------|
| **Scope** | "For Phase [N] ([Name]) — what should it include? Fields, behaviors, data shapes, interactions." |
| **Decisions** | "Any key choices for this phase? Storage, validation, UX patterns, what to skip." |
| **Context** | "Any constraints, tone rules, or notes shaping this phase?" |

Do **not** write any files until the user has answered all three questions.

## Step 5 — Create the Spec Directory

Name: `specs/YYYY-MM-DD-<slug>/` using today's date.

### Write `requirements.md`

```markdown
# Phase [N] Requirements — [Name]

## Scope
[Specific deliverables — fields, behaviors, data shapes. Draw from user's answer.]

## Out of Scope
[Explicitly excluded items — prevents scope creep.]

## Decisions
### [Decision Title]
[What was decided and why — from user's answer + your judgment.]

### [Decision Title]
[What and why.]

## Context
[Why this phase exists, what it proves, constraints.]

## Stakeholder Notes
- **[Persona from mission.md]** needs [specific requirement]
- **[Persona from mission.md]** [has no requirements / needs X] this phase
```

### Write `plan.md`

```markdown
# Phase [N] Plan — [Name]

## Group 1 — [Name]
1. [Task — specific and implementable]
2. [Task]
3. [Task]

## Group 2 — [Name]
4. [Task]
5. [Task]

## Group 3 — Verify
6. Run `npm run typecheck` (or equivalent) — must exit 0
7. Run `npm run dev` — confirm [expected behavior]
8. Confirm [specific check from validation.md]
```

Rules for plan.md:
- Each group is independently implementable
- Groups ordered by dependency (data → components → routes → verify)
- Last group is always "Verify" with typecheck + dev server + specific checks
- Tasks are numbered sequentially across all groups

### Write `validation.md`

```markdown
# Phase [N] Validation — [Name]

## Definition of Done
All must be true before this branch is merged.

### 1. [Code quality check]
[Command] — must [result].

### 2. [App runs]
[Command] — [expected behavior].

### 3. [Core functionality]
[Specific assertions — HTTP status, response contains X, DB has Y, etc.]

### 4. [Decision verification]
[Verify a specific decision from requirements.md was implemented.]

## Not Required
- [e.g. No automated tests this phase]
- [e.g. Browser rendering not checked (curl sufficient)]
```

## Step 6 — Present to User

> Spec written to `specs/YYYY-MM-DD-<slug>/`. Review the three files and tell me what to change, or say "implement" to start building.

## Constraints

- Respect `constitution/tech-stack.md` — no new dependencies without user approval
- Follow existing conventions already in the codebase
- Keep scope focused and independently shippable
- Reference personas by name from `constitution/mission.md`
- If the user's answers are vague, make reasonable choices and flag uncertainties in requirements.md
