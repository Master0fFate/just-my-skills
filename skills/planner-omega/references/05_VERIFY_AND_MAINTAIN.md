# 05 — Verification, Audit, and Maintenance

## Evidence hierarchy

1. **Directly verified:** inspected artifact, test report, signed approval, observed output, logged measurement.
2. **User-reported:** accepted as a report, kept distinct from direct verification where material.
3. **Documented external fact:** current primary source with access date/version.
4. **Proposed:** design, hypothesis, estimate, intended file, or planned task.
5. **Unknown:** open decision or unrun check.

Never convert categories 4–5 into `done` or `[x]`.

## Status semantics

Use one task/phase vocabulary across all plans:

| Status | Meaning |
|---|---|
| `pending` | Work has not started or has not produced verified activity yet |
| `in_progress` | Work has active evidence of progress but has not passed its gate |
| `blocked` | A named prerequisite, dependency, or approval prevents progress |
| `deferred` | Explicitly moved out of current delivery scope |
| `done` | Required acceptance check ran and passed with recorded evidence |

Keep two separate labels distinct from task status:
- **Artifacts/diagrams:** `Proposed`, `Existing`, or `Mixed`.
- **Decisions:** `Open` or `Accepted` (an accepted decision or plan document is not completed implementation).

## New plan review checklist

- Does the stated outcome match the user's request?
- Is each major outcome represented across anatomy, deliverables, WBS, and phases with clear, non-overlapping ownership?
- Are existing and proposed files labeled honestly, with no orphaned outputs or dependency cycles?
- Does every phase have a concrete deliverable and testable exit gate, with the smallest credible proof early?
- Are tasks specific and checkable, with all unverified implementation checkboxes left open?
- Does the first work session start from the user's actual current state?
- Are external claims grounded per `references/plan-contract.md` and all internal `#anchor` links valid?

## Update, expand, and audit protocol

1. Inspect the existing plan and real project state; never treat checkboxes alone as proof of implementation.
2. Preserve stable headings, `#anchor` links, task IDs, decisions, and evidence-backed `[x]` items; do not reset the file.
3. Revise only affected branches, dependencies, and first-session priorities, logging changes with the compact change note in `references/plan-contract.md`.
4. For audits, report a mismatch table (`Claimed | Observed | Evidence | Recommended correction`) and explicitly note any inaccessible files or systems.

## Progress update pattern

```markdown
### Progress update — YYYY-MM-DD

**Status:** in_progress  
**Done since last review:** WP-02.01 (evidence: link or artifact).  
**In progress:** WP-02.02.  
**Blocked:** WP-03 (requires decision D-04).  
**Changed:** Moved handover training earlier; see D-05.  
**Next:** Run the first end-to-end test and record results.
```

## Validator scope

`scripts/validate_plan.py` checks Markdown structure only (code fences, heading anchors, and checkbox syntax) — never factual accuracy or project feasibility. Review semantics and evidence directly.
