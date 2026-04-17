---
name: sdd
description: Initializes Spec-Driven Development in any project. Creates the Constitution (constitution/), feature spec templates (specs/), and CLAUDE.md, interviews the user, and drafts mission.md, tech-stack.md, and roadmap.md. /feature-spec and /changelog are available as global skills. Trigger when the user says "/sdd", "init SDD", "set up spec-driven development", or "start a new project with SDD".
---

# Initialize Spec-Driven Development

## Pre-flight Check

1. Run `pwd` to confirm the project directory.
2. If `constitution/mission.md` already exists, warn: "This project already has an SDD Constitution. Reinitialize or continue?" If continue — stop. If reinitialize — back up existing files first.

## Step 1 — Create the Directory Structure

```bash
mkdir -p constitution specs/_template
```

## Step 2 — Write All Template Files

Create every file below using the Write tool. These are templates — filled in later during the interview.

---

### File: `CLAUDE.md`

```markdown
# [Project Name]

## Constitution

This project uses Spec-Driven Development. Read these files before implementing any feature:

- `constitution/mission.md` — Why: vision, motivation, personas, scope, success metrics
- `constitution/tech-stack.md` — How: system design, pipeline, API, data model, dependencies
- `constitution/roadmap.md` — When: phased plan with replanning log

## Feature Workflow

1. **Specify**: Run `/feature-spec` to start the next phase — it reads the roadmap, interviews you, and writes a spec in `specs/YYYY-MM-DD-<name>/`
2. **Implement**: Point the agent at the spec files (requirements.md, plan.md, validation.md)
3. **Validate**: Follow validation.md checks before merging
4. **Changelog**: Run `/changelog` before merging to update CHANGELOG.md

## Process Rules

- No new dependencies without user approval
- Follow existing conventions in the codebase
- Each phase must be independently shippable
- Update constitution/roadmap.md during replanning between phases

## Skills

- `/feature-spec` — Start the next feature phase
- `/changelog` — Generate/update CHANGELOG.md from git history
```

---

### File: `constitution/mission.md`

```markdown
# [Project Name]

## Overview

**[Project Name]** is a [type of application] that:

1. **[Verb 1]** — [core capability 1]
2. **[Verb 2]** — [core capability 2]
3. **[Verb 3]** — [core capability 3]

## Motivation

Why does this project need to exist? Describe 2-3 specific gaps:

- **Gap 1:** [e.g., "No self-report channel for X"]
- **Gap 2:** [e.g., "No taxonomy for Y"]
- **Gap 3:** [e.g., "No longitudinal record for Z"]

## Target Audience

- **[Name]** ([Role]): [What they need]
- **[Name]** ([Role]): [What they need]

## Scope

### MVP Delivers

- [ ] [Capability 1]
- [ ] [Capability 2]
- [ ] [Capability 3]

### Deferred (Post-MVP)

- [Excluded thing 1 — reason]
- [Excluded thing 2 — reason]

## Success Metrics

| What We Measure | Success Threshold | Method |
|-----------------|-------------------|--------|
| [metric] | [threshold] | [how to measure] |

## Open Questions

1. [Question 1]
2. [Question 2]
```

---

### File: `constitution/tech-stack.md`

```markdown
# [Project Name] — Tech Stack

## System Design

> One paragraph: what the system is, how the pieces connect.

**Architectural layers:**

```
Frontend:    [e.g. Next.js Dashboard + API Routes]
Services:    [e.g. Engine → Selection → Processor]
Storage:     [e.g. SQLite via Drizzle ORM]
Background:  [e.g. Periodic jobs via setInterval]
```

## Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `[API_KEY]` | (required) | [purpose] |
| `[DATABASE_PATH]` | [default] | [purpose] |

## Core Pipeline

```
1. VALIDATE
   ├── [what is validated]
   └── [failure handling]
2. [STEP NAME]
   ├── [what happens]
   └── [what it produces]
3. FINALIZE
   ├── [what is persisted]
   └── [what is returned]
```

## Components

### [Component 1]

**Input:** [what it receives]
**Output:** [what it produces]
**Key logic:** [critical rules, thresholds]

## API Design

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/[resource]` | [description] |
| `GET` | `/[resource]` | [description] |
| `GET` | `/[resource]/:id` | [description] |

### Response Example

```json
{ "id": "...", "field": "value" }
```

### Error Responses

| Status | Code | Meaning |
|--------|------|---------|
| 400 | `INVALID_REQUEST` | [when] |
| 404 | `NOT_FOUND` | [when] |

## Data Model

**[table_name]**

| Column | Type | Constraints | Notes |
|--------|------|-------------|-------|
| `id` | TEXT | PK | UUID v4 |
| `field` | TEXT | NOT NULL | |

## Tech Choices

| Layer | Technology | Rationale |
|-------|-----------|-----------|
| Framework | [choice] | [why] |
| Language | [choice] | [why] |
| Database | [choice] | [why] |

## Dependencies

```json
{
  "dependencies": { "[package]": "^[version]" },
  "devDependencies": { "[package]": "^[version]" }
}
```

## Project Layout

```
src/
├── app/
│   ├── api/[resource]/route.ts
│   └── [pages]/page.tsx
├── lib/
│   ├── db/schema.ts
│   └── [engine]/
└── types/
```

## Testing Approach

### Smoke Test: [Core Workflow]
- [Step 1] → Verify [assertion]

## Constraints

- **Performance:** [e.g. API P95 < 5s]
- **Security:** [e.g. data encrypted at rest]

## Open Questions

1. [e.g., "At what scale does the DB become a bottleneck?"]
```

---

### File: `constitution/roadmap.md`

```markdown
# Roadmap

Phases are intentionally small — each one is a shippable slice, independently reviewable and testable.

---

## Phase 1 — [Name]

- [Bullet 1]
- [Bullet 2]

## Phase 2 — [Name]

- [Bullet 1]
- [Bullet 2]

## Phase 3 — [Name]

- [Bullet 1]
- [Bullet 2]

## Phase 4 — Polish & Hardening

- Error pages (404, 500)
- Input sanitization
- Logging middleware

---

Later phases (not yet planned): [high-level items].

## Replanning Log

| Date | Phase Completed | What Changed | Why |
|------|----------------|--------------|-----|
```

---

### File: `specs/_template/requirements.md`

```markdown
# Phase [N] Requirements — [Feature Name]

## Scope

[What this phase delivers. Be specific about fields, behaviors, data shapes.]

## Out of Scope

- [Excluded item 1]
- [Excluded item 2]

## Decisions

### [Decision Title]
[What and why.]

## Context

[Why this phase exists and what it proves.]

## Stakeholder Notes

- **[Persona]** needs [requirement]
```

---

### File: `specs/_template/plan.md`

```markdown
# Phase [N] Plan — [Feature Name]

## Group 1 — [Name]

1. [Task]
2. [Task]
3. [Task]

## Group 2 — [Name]

4. [Task]
5. [Task]

## Group 3 — Verify

6. Run `npm run typecheck` — must exit 0
7. Run `npm run dev` — confirm [expected behavior]
8. Confirm [specific check]
```

---

### File: `specs/_template/validation.md`

```markdown
# Phase [N] Validation — [Feature Name]

## Definition of Done

All must be true before this branch is merged.

### 1. [TypeScript compiles / Code quality]
`npm run typecheck` — exit 0, no errors.

### 2. [Server starts / App runs]
`npm run dev` — starts without errors.

### 3. [Core functionality]
[Specific assertions — HTTP status, response contains X, etc.]

### 4. [Decision from requirements.md]
[Verify a specific decision was implemented.]

## Not Required

- [e.g. No automated tests this phase]
- [e.g. Browser rendering not checked]
```

---

## Step 3 — Initialize Git

```bash
git init
```

## Step 4 — The Interview (one question at a time)

**Do NOT create any files until the interview is complete.** No mkdir, no templates. Just conversation.

Ask one question at a time. Wait for the user's answer before asking the next. Keep it natural — like talking to a colleague, not filling a form.

### Question 1: The Idea

> "Let's set up your project. What are you building?"

Accept anything — a sentence, a paragraph, a vague idea. If too vague, ask a natural follow-up ("Can you tell me more about what it does?").

### Question 2: The Users

> "Who's it for? Any specific types of users?"

If the user gives vague roles, suggest named personas: "What if we give them names? Like 'Alex is a student who...' — it makes the specs feel real."

### Question 3: The Stack

> "Any tech preferences? Framework, language, database — or I can suggest something."

If they say "you decide" — pick sensible defaults based on what they're building. Briefly mention what you chose and why.

### Question 4: Anything Else?

> "Anything else I should know? Constraints, inspirations, things you definitely want or don't want — throw it all in."

This is the catch-all. Users may mention offline support, no auth for MVP, inspired by [app], budget, timeline, anything.

## Step 5 — Draft the Constitution

Now create the directory structure and write all files with real content from the interview.

```bash
mkdir -p constitution specs/_template
```

Based on the user's answers, fill in the template structures from Step 2 with real content. No placeholders. No `[Project Name]` brackets.

### Rewrite `constitution/mission.md`

Fill in with real project details:
- **Overview**: 3-6 numbered capabilities from the user's description
- **Motivation**: 2-3 specific gaps this project addresses
- **Target Audience**: Named personas from the interview
- **MVP Delivers**: 4-6 concrete deliverables
- **Deferred**: 2-3 explicit exclusions with reasons
- **Success Metrics**: 3-5 rows with thresholds AND measurement methods
- **Open Questions**: 2-3 unresolved questions

### Rewrite `constitution/tech-stack.md`

Fill in based on user's preferences (or choose sensible defaults):
- System design with architectural layers
- Core pipeline with step-by-step flow
- 2-4 components with inputs/outputs
- API endpoints + response examples
- Data model with 2-4 tables
- Tech choices with rationale
- Dependencies JSON
- Project layout tree
- 2-3 smoke tests

### Rewrite `constitution/roadmap.md`

Break MVP into 4-6 small phases:
- 2-4 bullets per phase, ordered by dependency
- Last phase is always "Polish & Hardening"
- Keep concise — detail lives in feature specs

### Update `CLAUDE.md`

Replace `[Project Name]` with the actual name.

## Step 6 — Present and Iterate

> "I've drafted the Constitution — constitution/mission.md, constitution/tech-stack.md, and constitution/roadmap.md. Review them and tell me what to change."

Let the user iterate until satisfied.

## Step 7 — Commit

```bash
git add constitution/ specs/ CLAUDE.md
git commit -m "$(cat <<'EOF'
Initialize SDD Constitution

- Draft constitution/mission.md with overview, motivation, personas, scope, metrics
- Draft constitution/tech-stack.md with system design, pipeline, API, data model
- Draft constitution/roadmap.md with phased plan
- Add feature spec templates in specs/_template/
- Add CLAUDE.md agent entry point

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>
EOF
)"
```

## Step 8 — Next Steps

Tell the user:

> Constitution committed. Ready for Phase 1.
>
> **Next:** `/feature-spec` to start your first feature phase — reads the roadmap, creates a branch, interviews you, writes the spec.

## Constraints

- Never create files before the interview is complete — conversation first, files second
- Never ask more than one question at a time
- If the user's answer is vague, ask a natural follow-up — don't guess silently
- Keep the interview to 4 questions max
- Files are written once with real content — no empty placeholders
- Never write code during init — only spec documents
- Keep phases small (2-4 bullets each)
