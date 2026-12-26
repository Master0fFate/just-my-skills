# PROJECT NAME — Master Plan

> **Outcome:** A specific observable result.  
> **Type:** Type of project; adapt the architecture.  
> **Status:** pending — proposed structure, not verified implementation.  
> **Version:** 0.1  
> **Updated:** YYYY-MM-DD

---

## Quick navigation

| Topic | Jump to |
|---|---|
| Direction | [Outcome and scope](#1-outcome-and-scope) |
| Structure | [Project architecture](#2-project-architecture) · [Artifacts and folders](#3-artifacts-and-folders) |
| Execution | [Work breakdown structure](#4-work-breakdown-structure) · [Dependencies and owners](#5-dependencies-and-owners) · [Execution phases](#6-execution-phases) |
| Control | [Quality and risks](#7-quality-and-risks) · [Decisions and evidence](#8-decisions-and-evidence) |
| Start | [First work session](#9-first-work-session) |

## 0. Using this plan

**Status policy:** Use `pending`, `in_progress`, `blocked`, `deferred`, and `done`. `[ ]` is unverified; `[x]` is verified with evidence. `Proposed` is not `Existing`. Update the decision log when structure changes.

### Project at a glance

```text
PROJECT NAME                              [PROPOSED]
├── 01 Define and verify outcome
├── 02 Prove the hardest assumption
├── 03 Create the primary deliverables
├── 04 Integrate / operate / validate
└── 05 Handover and maintain
```

**Current focus:** One sentence naming the next meaningful proof.

## 1. Outcome and scope

### 1.1 Promise

> One testable statement about the result this project will produce.

### 1.2 Who or what benefits

Describe relevant users, stakeholders, or intended use.

### 1.3 Scope boundaries

| Included now | Later / excluded | Reason |
|---|---|---|
| Define a concrete capability | Explicit non-goal | Avoid hidden scope |

### 1.4 Measures of success

- [ ] Confirm a realistic success criterion and how it will be observed.
- [ ] Record the evidence required to consider the final output accepted.

### 1.5 Assumptions and constraints

Label unverified facts and fixed requirements.

## 2. Project architecture

### 2.1 Project anatomy

```text
PROJECT SYSTEM                            [PROPOSED]
├── Main outcome / experience
│   ├── Core pathway
│   └── Exception / recovery pathway
├── Essential component / workstream A
├── Essential component / workstream B
├── Supporting operations
└── Verification and handover
```

### 2.2 Responsibility boundaries

| Part | Purpose | Inputs | Outputs | Owner / role | Proof |
|---|---|---|---|---|---|
| Component A | Why it exists | Required inputs | Real deliverable | Unassigned | Defined inspection/test |

### 2.3 Major workflows and interfaces

```text
Input or request
    └── Prepare
        ├── Main path → Output → Proof
        └── Exception → Recovery / stop
```

## 3. Artifacts and folders

Do not claim proposed paths already exist. Change the tree to match the actual domain and existing layout; for physical projects, use artifact and physical-part trees as needed.

```text
project/                                  [PROPOSED]
├── 00-control/
│   ├── MASTER_PLAN.md
│   ├── decisions.md
│   └── risks.md
├── 01-inputs/
│   └── evidence/
├── 02-work/
│   └── deliverables/
├── 03-verification/
│   └── results/
└── 04-handover/
    └── final/
```

| Path / artifact | Purpose | Existing or proposed | Responsible role | Accepted when |
|---|---|---|---|---|
| `00-control/MASTER_PLAN.md` | Project source of truth | Proposed | Project lead | Versioned and reviewed |

## 4. Work breakdown structure

```text
PROJECT WORK                              [PROPOSED]
├── WP-01 Confirm direction
│   ├── WP-01.01 Requirements and constraints
│   └── WP-01.02 Proof of feasibility
├── WP-02 Produce core deliverables
│   ├── WP-02.01 Prepare inputs
│   └── WP-02.02 Make first usable result
├── WP-03 Integrate and verify
└── WP-04 Deliver and sustain
```

### WP-01 — Confirm direction

**Owner:** Unassigned.  
**Output:** Approved constraints and success criteria.  
**Depends on:** Inputs from user/stakeholders.  
**Done when:** An acceptance record exists.

- [ ] Write the measurable outcome and explicit non-goals.
- [ ] Confirm critical constraints or mark open decisions.
- [ ] Record the approval or result of the feasibility check.

### WP-02 — Produce the core deliverables

**Owner:** Unassigned.  
**Output:** One complete representative result.  
**Depends on:** WP-01 proof.  
**Done when:** The main workflow succeeds in a realistic test.

- [ ] Prepare the minimum necessary inputs.
- [ ] Build or execute the smallest complete outcome.
  - [ ] Run a normal case and capture output.
  - [ ] Run a failure case and document recovery.
- [ ] Save test evidence and revise the design.

### WP-03 — Integrate and verify

**Owner:** Unassigned.  
**Output:** Integrated deliverables with acceptance evidence.  
**Depends on:** WP-02 core deliverables.  
**Done when:** Required acceptance checks pass and exceptions are owned.

- [ ] Verify handoffs between major parts.
- [ ] Record acceptance evidence for required criteria.

### WP-04 — Deliver and sustain

**Owner:** Unassigned.  
**Output:** Handed-over final deliverables and maintenance notes.  
**Depends on:** WP-03 acceptance evidence.  
**Done when:** Handover is accepted and ownership is clear.

- [ ] Package and hand over the final deliverables.
- [ ] Confirm the recipient can use or maintain the result.

## 5. Dependencies and owners

| Package | Prerequisite | Can run in parallel? | Blocker / decision |
|---|---|---|---|
| WP-02 | WP-01 | Some support work | Confirm feasibility |

```text
Validate premise → Core result → Integration → Acceptance → Handover
                      └──> Supporting content ──────────┘
```

## 6. Execution phases

### Phase 0 — Establish the true starting state

**Status:** pending  
**Goal:** Separate known facts from proposed work.  
**Depends on:** Access to available inputs.

- [ ] Check whether project materials already exist.
- [ ] Record key unknowns and choose the smallest feasibility test.

**Deliverable:** Baseline and feasibility plan.  
**Exit gate:** Existing vs. proposed is clear; critical test has a defined result.

### Phase 1 — Complete the first real proof

**Status:** pending  
**Goal:** Demonstrate the essential result with minimal scope.  
**Depends on:** Phase 0 gate.

- [ ] Prepare the smallest credible test setup.
- [ ] Run the central process end to end.
- [ ] Capture evidence and adjust design if needed.

**Deliverable:** Demonstrated proof and findings.  
**Exit gate:** Observable outcome reproduced with documented limitations.

### Phase 2 — Complete, verify and hand over

**Status:** pending  
**Goal:** Make the entire intended result reliable and usable.  
**Depends on:** Phase 1 findings.

- [ ] Complete the remaining required work packages.
- [ ] Verify quality and failure/recovery behavior.
- [ ] Record acceptance and handover evidence.

**Deliverable:** Accepted output.  
**Exit gate:** Required success checks pass; recipient accepts the result.

## 7. Quality and risks

### Quality evidence

- [ ] Define practical tests, reviews, inspections, or rehearsals for each critical component.
- [ ] Record proof and unresolved failures.

### Risks

| Risk | Effect | Signal | Mitigation / proof |
|---|---|---|---|
| Critical assumption may be wrong | Rework | Failed pilot | Test before major investment |

## 8. Decisions and evidence

| ID | Decision or open issue | Status | Evidence / reason | Date |
|---|---|---|---|---|
| D-01 | Choose the primary approach | Open | First pilot result | Not set |

Only include source links when actually used. Track change history when the plan is revised.

## 9. First work session

- [ ] Inspect the starting materials and record which components already exist.
- [ ] Write the primary success criterion and top two unknowns.
- [ ] Choose the smallest realistic test and its expected result.
- [ ] Prepare the required inputs and run that test.
- [ ] Save evidence and update the work-breakdown priorities.

**First visible success:** A specified real artifact, observed behavior, approved decision, or tested outcome that clearly moves the project forward.
