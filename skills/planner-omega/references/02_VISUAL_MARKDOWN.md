# 02 — Visual Markdown Grammar

Use clean GitHub-flavored Markdown. The appearance comes from **hierarchy, spacing, consistent patterns, and legible structure**, not special fonts, color, HTML, or emoji wallpaper.

## Document silhouette

```text
MASTER PLAN
├── Clear title + one-sentence promise
├── Compact metadata quote
├── Divider
├── Quick navigation table
├── 0. How this plan works
│   ├── State legend
│   ├── Project at a glance tree
│   └── Current focus
├── 1. Outcome and boundaries
├── 2. Architecture / project anatomy
├── 3. Deliverables / artifact organization
├── 4. Work breakdown structure
├── 5. Dependencies / interfaces / responsibilities
├── 6. Implementation or execution phases
│   ├── Goals
│   ├── Nested checkboxes
│   └── Gates
├── 7. Quality, risk, decisions
└── 8. Exact first work session
```

Adapt naming, depth, and number of sections to the domain. A software project might need component interfaces; a museum exhibition might need floor plan, installation and loan agreements. Keep the **same visual grammar**.

## Title and metadata

```markdown
# PROJECT — Master Plan

> **Outcome:** One short, concrete sentence.  
> **Type:** Research project / product / event / etc.  
> **Status:** Proposed; implementation not verified.  
> **Version:** 0.1  
> **Updated:** YYYY-MM-DD

---
```

Metadata is a compact scan target, not marketing copy. Use only fields relevant to the work.

## Quick navigation

A small two-column table with 5–9 rows:

```markdown
## Quick navigation

| Find | Jump to |
|---|---|
| Outcomes | [Scope](#1-outcome-and-scope) |
| Structure | [Architecture](#2-project-architecture) · [Artifact tree](#3-artifacts-and-folders) |
| Actions | [Work breakdown](#4-work-breakdown-structure) · [Phases](#6-execution-phases) |
| Control | [Dependencies](#5-dependencies-and-owners) · [Risks](#7-risks-and-decisions) |
| Start | [First session](#8-first-work-session) |
```

Navigation targets MUST exist. GitHub anchor convention: lowercase heading text, remove punctuation, replace spaces with hyphens; duplicate headings can create suffixes. Use unique headings and validate when possible.

## Three visual scales

**Level 1:** `#` title once.  
**Level 2:** `## 1. Major section` numbered consistently.  
**Level 3:** `### 1.1 Specific deliverable` or `### Phase 1 — Name`.  
**Level 4:** `####` only when deeper structure improves navigation.

Use `**Purpose:**`, `**Output:**`, `**Done when:**`, `**Depends on:**`, `**Owner:**` as small scan anchors. Avoid paragraphs in all-bold type and avoid a divider after every three lines.

## Trees

Use fenced `text` blocks and real box characters:

```text
project/
├── docs/                          # Decisions and the master plan
│   ├── MASTER_PLAN.md
│   └── decisions.md
├── work/                          # Project-specific output
└── verification/                  # Evidence of completion
    └── results/
```

- Align short annotations; do not require exact column widths across very long names.
- Use `├──` except for a final sibling, which uses `└──`.
- Show directory markers `/` for paths, not abstract process nodes.
- Mark diagrams **[PROPOSED]**, **[EXISTING]**, or **[MIXED]** when status could be confused.
- Visual `[ ]` strings in code blocks are not live checkboxes: never count them as tasks.
- Keep trees readable at standard screen widths; split long trees by bounded subsystem when necessary.

## Real nested checkboxes

```markdown
- [ ] **WP-02.01 — Prepare the core deliverable.**
  - [ ] Collect the approved inputs into `project/inputs/`.
  - [ ] Create the first testable output.
  - [ ] Review the output against the acceptance criteria.
- [ ] **WP-02.02 — Prove the workflow.**
  - [ ] Run one realistic case from start to finish.
  - [ ] Capture proof and record exceptions.
```

Tasks have **verbs, evidence and boundaries**. Do not use 30 vague checkboxes to suggest comprehensiveness. Keep non-actionable facts as plain bullets or prose.

## Layout rhythm

- One strong heading, a short explanation, then a tree or table as needed.
- Prefer a tree for hierarchy, a table for comparisons/ownership, and checkboxes for actions.
- Leave blank lines before and after code fences, headings, and tables.
- Use `---` only between major document regions or before an appendix.
- Use short direct language and specific nouns. Avoid filler phrases, giant blocks of text, and redundant summaries.
- Prefer no emoji. If the project requires visual symbols, use a small consistent set.
- Use plain Markdown, not HTML-heavy custom layouts or hardcoded colors.

## Table patterns

| Use case | Columns |
|---|---|
| Phase index | ID / Phase / Output / Gate / State |
| Artifact register | Path or artifact / Owner / Purpose / Status |
| Dependency map | Work package / Depends on / Can run in parallel / Blocker |
| Risk register | Risk / Effect / Early signal / Mitigation |
| Decisions | ID / Decision / Rationale / Date / Status |
| Evidence | Task ID / Evidence source / Verification / Date |

Tables are for **relationships**. If the table contains one value repeated twenty times, reconsider the format.

## Failure patterns

**Do not:** create a software-style folder tree for a non-digital project; mark unchecked work as completed; insert invalid anchors; confuse a tree diagram with actionable checklist; create dense unscannable nested lists; invent owner names or dates; reuse one static roadmap for every project.

**Do:** make each diagram explain a real structural question, and ensure each planned output has somewhere to live and a way to be checked.
