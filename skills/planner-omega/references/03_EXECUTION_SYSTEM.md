# 03 — Execution System: From Architecture to Verified Work

## 1. Work-package contract

A work package is more than a task bucket. It connects **requirements → outputs → owner → dependencies → acceptance → evidence**.

Use this shape for consequential work:

```markdown
### WP-03 — Prototype the primary workflow

**Objective:** Prove the key result with minimum cost.  
**Owner:** Unassigned (role: delivery lead).  
**Inputs:** Approved concept and test materials.  
**Outputs:** Tested prototype + findings report.  
**Depends on:** WP-01 feasibility; WP-02 access to inputs.

- [ ] Prepare a realistic sample and success criteria.
  - [ ] Record the sample's source and any constraints.
- [ ] Produce a minimal working result.
- [ ] Test success, failure, and recovery cases.
- [ ] Save evidence and record changes needed.

**Done when:** Another person can reproduce the result using the documented inputs, and all critical failures have owners.
```

If no owner is known, write `Unassigned` and create an assignment task when needed. Do not guess a role/person solely to fill a table.

## 2. Work tree → checklist → evidence

The WBS tree is for scope, not work tracking. The checklist is for actions. The evidence register is for proof.

```text
WP-02 Deliver core capability
├── WP-02.01 Prepare inputs
├── WP-02.02 Build a small complete result
└── WP-02.03 Verify and package the result
```

```markdown
- [ ] **WP-02.01 — Prepare required inputs.**
  - [ ] Confirm input owners and required formats.
  - [ ] Save an approved input bundle.
- [ ] **WP-02.02 — Produce a complete demonstration.**
  - [ ] Execute the workflow on one representative case.
  - [ ] Record deviations and correct blocking issues.
```

Do not mark the WBS tree complete merely because some of its checkboxes are checked.

## 3. Phases must make sense in dependency order

An example **adaptive** phase pattern, not a required sequence:

| Phase shape | Result | Gate |
|---|---|---|
| Frame | Agreed outcome, assumptions and boundaries | Critical unknowns documented |
| Prove | One representative end-to-end outcome | Proof recorded; major risk bounded |
| Build | Core deliverables assembled | Primary acceptance criteria pass |
| Integrate | Components/people/processes work together | Handoffs verified |
| Validate | Safety, quality, user and operational checks pass | Evidence complete |
| Deliver | Handover and initial operation | Recipient can use or operate the result |

For an event, delivery may be the event itself; for research, it may be publication or a handoff; for a physical project, it may be inspection and commissioning. Choose names that reflect the actual initiative.

Every phase contains:
- **Goal** (one sentence).
- **Depends on** (real prerequisites).
- **Tasks** (nested actionable `- [ ]`).
- **Deliverable** (artifact/capability/result).
- **Exit gate** (objective proof).
- **State** (`Not started`, `In progress`, `Blocked`, `Verified complete`; no fabricated percentages).

## 4. Acceptance criteria

Good acceptance checks are measurable or observable:

- A deliverable exists at a named location and has a reviewed version.
- A test result matches a defined expected outcome; exceptions are tracked.
- A rehearsal or handover runs without intervention beyond the allowed threshold.
- A stakeholder confirms approval and the record is saved.
- A dependency owner acknowledges receipt of an input with format/quality requirements met.

Avoid “ready”, “works”, “done”, “looks professional”, and “fully tested” without a test definition.

## 5. Risk-first, not polish-first

Order work to answer the project-killing questions early:

1. What key premise might be false?
2. What external permission/material/tool might be unavailable?
3. Which boundary/interface could fail even when components work independently?
4. What is the cheapest realistic end-to-end test?
5. What would force a change in architecture or scope?

Write these as **validation checkboxes** with evidence requirements. Reserve late phases for refinement, operational hardening and polish.

## 6. Status and progress control

Prefer a compact state index:

| ID | Outcome | Status | Next proof | Blocker |
|---|---|---|---|---|
| WP-01 | Requirements approved | Not started | Recorded decision | None known |
| WP-02 | First demonstration | Blocked | Input access test | Missing input |

Only set `[x]` when evidenced. Preserve `[x]` in updates unless evidence contradicts it; if it does, explain correction in change log. Phase exit gates are stronger than task counts. Do not calculate “84% done” from heterogeneous checkboxes and imply scientific precision.

## 7. Exact first session

The last major section must identify a **small, executable sequence** from the current known state, usually 4–8 tasks:

- [ ] Locate or create the single source-of-truth plan.
- [ ] Inspect existing materials and record what exists versus what is proposed.
- [ ] Confirm the highest-risk assumption with a small test.
- [ ] Create the minimum deliverable skeleton, not the whole future system.
- [ ] Run the first representative workflow and save results.
- [ ] Record the next blocker and adjust the plan.

Adapt every action to the real project. Do not call this list “first session” unchanged for all users.

## 8. Meeting, handoff and maintenance cadence

Where a project lasts weeks or involves multiple parties, add:

- Review interval: e.g., weekly, or `To decide` if unknown.
- Artifact custodian: who keeps the plan current.
- Entry/exit criteria for each handoff.
- Decision protocol: who can approve changes.
- Change log: date, reason, affected WBS IDs, downstream impact.

For solo short projects, keep governance minimal; structure should reduce work, not become the work.

### Agile feedback loop

Use this when feedback could change the order or value of the remaining work. It draws on the [Agile Manifesto principles](https://agilemanifesto.org/principles.html); it does not require sprints or a separate backlog.

1. Plan the next usable piece in detail: name who can try it, what they should be able to do, and what you want to learn. Keep later work provisional while preserving known dependencies and required checks.
2. After each demo, record the acceptance result separately from what the user did or said. If nobody has tried it yet, mark feedback as pending; a passing test is not user feedback.
3. Update the existing plan: note what moves up, waits, drops, or stays put and why. Keep the affected task IDs, respect dependencies, and name the next unblocked action. Propose out-of-scope ideas rather than silently adding them.

For example, a user can create a task card and move it to Done, but cannot tell who owns it. The move check passes; the ownership feedback moves the planned assignment feature ahead of card colors.
