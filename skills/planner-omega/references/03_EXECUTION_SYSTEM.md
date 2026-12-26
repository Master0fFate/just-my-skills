# 03 — Execution System: From Architecture to Verified Work

## 1. Work-package contract

A work package links **requirements → outputs → owner → dependencies → acceptance → evidence**. Use this shape for consequential work:

```markdown
### WP-03 — Prototype the primary workflow

**Status:** pending  
**Owner:** Unassigned (role: delivery lead).  
**Output:** Tested prototype and findings report.  
**Depends on:** WP-01 feasibility; WP-02 access to inputs.  
**Done when:** Another person reproduces the result using documented inputs, and critical failures have owners.

- [ ] Prepare a realistic sample and success criteria.
  - [ ] Record the sample's source and constraints.
- [ ] Produce a minimal working result.
- [ ] Test success, failure, and recovery cases.
- [ ] Save evidence and record required changes.
```

Write `Unassigned` when no owner is known; never invent a name to fill a field.

## 2. Work tree → checklist → evidence

The WBS tree defines scope; checkboxes track executable actions; the evidence register holds proof. Do not mark a WBS branch `done` solely because a subset of its checkboxes are ticked.

## 3. Adaptive execution phases

Example phase progression (rename and combine to fit the domain — e.g. commissioning for physical work, rehearsal/delivery for events, publication for research):

| Phase shape | Result | Exit gate |
|---|---|---|
| Frame | Agreed outcome, assumptions, and boundaries | Critical unknowns documented |
| Prove | One representative end-to-end outcome | Proof recorded; top risk bounded |
| Build | Core deliverables assembled | Primary acceptance criteria pass |
| Integrate | Components, people, and processes work together | Handoffs verified |
| Validate | Safety, quality, user, and operational checks pass | Evidence complete |
| Deliver | Handover and initial operation | Recipient can use or operate the result |

Every phase specifies:
- **Status:** `pending`, `in_progress`, `blocked`, `deferred`, or `done` (never fabricated percentages).
- **Goal:** one sentence.
- **Depends on:** real prerequisites.
- **Tasks:** nested actionable `- [ ]` items.
- **Deliverable:** tangible artifact, capability, or result.
- **Exit gate:** objective proof.

## 4. Acceptance criteria

Make checks observable:
- A deliverable exists at a named path with a reviewed version.
- A test or rehearsal matches expected behavior and logs exceptions.
- A stakeholder records approval or a downstream owner confirms input format/quality.

Avoid vague words ("ready", "works", "looks professional", "fully tested") without defining the check.

## 5. Risk-first sequencing

Answer project-killing questions before polishing:
1. Which key premise could be false?
2. Which external permission, material, or tool could block progress?
3. Which boundary could fail even when individual parts work?
4. What is the cheapest realistic end-to-end proof?
5. What finding would force an architecture or scope change?

Turn these into early validation checkboxes; reserve late phases for hardening and polish.

## 6. Status index and first session

Track package state in a compact index using the unified vocabulary (`pending`, `in_progress`, `blocked`, `deferred`, `done`):

| ID | Outcome | Status | Next proof | Blocker |
|---|---|---|---|---|
| WP-01 | Requirements approved | pending | Recorded decision | None known |
| WP-02 | First demonstration | blocked | Input access test | Missing input |

Phase exit gates outweigh raw checkbox counts; never compute faux-precise completion percentages across heterogeneous tasks.

Close every master plan with Section 9 (**First work session** — see `assets/MASTER_PLAN_SKELETON.md`): 4–8 concrete actions grounded in the user's current context leading to one visible proof. Adapt every item to the actual project rather than pasting boilerplate.

## 7. Cadence and maintenance

For multi-week or multi-party work, define a review interval (or `To decide`), plan custodian, handoff entry/exit criteria, approval authority, and a brief change log (see `references/plan-contract.md` for the change-note format). Keep solo short projects lightweight.

### Agile feedback loop

Use this when user feedback could reorder remaining work. It draws on the [Agile Manifesto principles](https://agilemanifesto.org/principles.html) without requiring sprints or a separate backlog.

1. Plan the next usable slice in detail: name who will try it, what they should be able to do, and what you want to learn. Keep later slices provisional while preserving hard dependencies and required checks.
2. After each demo, record technical acceptance separately from observed user behavior and feedback. If nobody has tried it, mark feedback `pending` — a passing test is not user feedback.
3. Update the existing plan: note what moves up, waits, drops, or stays put and why. Keep affected task IDs, honor dependencies, and name the next unblocked action. Propose out-of-scope ideas instead of silently adding them.

Example: a user can create a task card and move it to Done, but cannot see who owns it. The move check passes; the ownership feedback moves task assignment ahead of card colors.
