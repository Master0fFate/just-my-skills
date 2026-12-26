# 02 — Visual Markdown Grammar

Use clean GitHub-flavored Markdown. Legibility comes from **hierarchy, spacing, consistent patterns, and clear structure** — not special fonts, custom HTML, or emoji wallpaper.

## Document silhouette

```text
MASTER PLAN
├── Clear title + one-sentence promise
├── Compact metadata quote
├── Divider
├── Quick navigation table
├── 0. Using this plan
│   ├── Status policy
│   ├── Project at a glance tree
│   └── Current focus
├── 1. Outcome and scope
├── 2. Project architecture
├── 3. Artifacts and folders
├── 4. Work breakdown structure
├── 5. Dependencies and owners
├── 6. Execution phases
│   ├── Status, goal, and dependencies
│   ├── Nested checkboxes
│   └── Deliverables and exit gates
├── 7. Quality and risks
├── 8. Decisions and evidence
└── 9. First work session
```

Adapt naming, depth, and section count to the domain while keeping the same visual grammar.

## Title and metadata

```markdown
# PROJECT — Master Plan

> **Outcome:** One short, concrete sentence.  
> **Type:** Research project / product / event / etc.  
> **Status:** pending — proposed structure, not verified implementation.  
> **Version:** 0.1  
> **Updated:** YYYY-MM-DD

---
```

Use only metadata fields relevant to the work.

## Quick navigation

A compact two-column table matching the 9-section skeleton with valid GFM anchors:

```markdown
## Quick navigation

| Topic | Jump to |
|---|---|
| Direction | [Outcome and scope](#1-outcome-and-scope) |
| Structure | [Project architecture](#2-project-architecture) · [Artifacts and folders](#3-artifacts-and-folders) |
| Execution | [Work breakdown structure](#4-work-breakdown-structure) · [Dependencies and owners](#5-dependencies-and-owners) · [Execution phases](#6-execution-phases) |
| Control | [Quality and risks](#7-quality-and-risks) · [Decisions and evidence](#8-decisions-and-evidence) |
| Start | [First work session](#9-first-work-session) |
```

Every anchor must target a real heading. GFM anchors lowercase heading text, strip inline formatting and punctuation (`[^\w\s-]`), replace each space with `-`, and append `-1`, `-2`, ... on duplicates. Prefer unique headings and check with `validate_plan.py`.

## Heading scales and scan labels

- **Level 1 (`#`):** document title once.
- **Level 2 (`##`):** major numbered sections.
- **Level 3 (`###`):** deliverables, work packages (`### WP-01 — Name`), or phases (`### Phase 1 — Name`).
- **Level 4 (`####`):** only when deeper hierarchy aids navigation.

Use consistent inline labels (`**Status:**`, `**Owner:**`, `**Output:**`, `**Depends on:**`, `**Done when:**`) as scan anchors. Avoid all-bold paragraphs and excessive `---` dividers.

## Trees

Use fenced `text` blocks with box characters (`├──` for siblings, `└──` for the final child):

```text
project/                                  [PROPOSED]
├── docs/                          # Decisions and the master plan
│   ├── MASTER_PLAN.md
│   └── decisions.md
├── work/                          # Project-specific output
└── verification/                  # Evidence of completion
    └── results/
```

- Show trailing `/` only for directories, not abstract process nodes.
- Place `[PROPOSED]`, `[EXISTING]`, or `[MIXED]` right-aligned on the root line whenever status could be confused.
- Text `[ ]` inside code fences are diagrams, never actionable checkboxes.
- Split oversized trees by subsystem so lines stay readable.

## Nested checkboxes

```markdown
- [ ] **WP-02.01 — Prepare the core deliverable.**
  - [ ] Collect approved inputs into `project/inputs/`.
  - [ ] Create the first testable output.
  - [ ] Review the output against acceptance criteria.
- [ ] **WP-02.02 — Prove the workflow.**
  - [ ] Run one realistic case from start to finish.
  - [ ] Capture proof and record exceptions.
```

Write tasks with verbs, boundaries, and checkable results. Keep non-actionable facts as prose or plain bullets.

## Tables and layout rhythm

| Use case | Columns |
|---|---|
| Phase index | ID / Phase / Output / Gate / Status |
| Artifact register | Path or artifact / Owner / Purpose / Status |
| Dependency map | Work package / Depends on / Can run in parallel / Blocker |
| Risk register | Risk / Effect / Early signal / Mitigation |
| Decisions | ID / Decision / Rationale / Date / Status |
| Evidence | Task ID / Evidence source / Verification / Date |

Use trees for hierarchy, tables for relationships, and checkboxes for actions. Leave blank lines around headings, fences, and tables. Use `---` only between major regions. Skip emoji unless the project explicitly requires them, and avoid HTML-heavy custom layouts.
