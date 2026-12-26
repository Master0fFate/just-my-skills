# 01 — Structural Method: Build the Project Before the Schedule

A durable plan needs an explicit **project anatomy** and a **work breakdown**. Diagrams must capture real relationships, not decoration.

## 1. Classify the project without forcing a template

| Question | What it determines |
|---|---|
| What is the final observable outcome? | Definition of completion |
| What is being created, changed, or run? | Domain model (product, process, event, research, physical system, service) |
| What must exist for the outcome to work? | Project anatomy / component map |
| What outputs will be saved, installed, or handed over? | Deliverable and folder tree |
| What work produces those outputs? | Work breakdown structure (WBS) |
| What must finish before another part can succeed? | Dependency map |
| Who approves, supplies, performs, or uses the work? | Role and interface map |
| What is uncertain or externally controlled? | Validation tasks and risks |

Start from known facts; mark gaps **Assumption** or **Open decision** rather than launching a long questionnaire.

## 2. Three trees, three jobs

### Project anatomy — *what the project consists of*

```text
PROJECT SYSTEM                            [PROPOSED]
├── Outcome / experience
│   ├── Primary workflow
│   └── Failure / exception path
├── Core capability / workstream A
├── Core capability / workstream B
├── Support and quality system
└── People, decisions, and operations
```

Parts should cover the outcome cleanly with clear boundaries and interfaces. Architecture may mean software modules, fabrication stations, research stages, event operations, or team workflows. Question any part with no clear role in the outcome.

### Deliverable and filing tree — *what artifacts exist and where they live*

```text
project/                                  [PROPOSED]
├── 00-control/
│   ├── MASTER_PLAN.md
│   ├── decisions.md
│   └── change-log.md
├── 01-discovery/
│   ├── research/
│   └── evidence/
├── 02-production/
│   ├── deliverables/
│   └── working-files/
├── 03-verification/
│   ├── checklists/
│   └── results/
└── 04-handover/
    ├── final-package/
    └── operations-guide.md
```

Use realistic repository paths for software; use drawings, permits, protocols, inventories, vendor records, or venue maps for physical, event, or research projects (or a plain deliverables tree if no digital hierarchy applies). Give key artifacts an owner, purpose, location, upstream input, and verification method. Label proposed files clearly and avoid speculative empty folder trees.

### WBS — *what work has to happen*

```text
WORK BREAKDOWN STRUCTURE                  [PROPOSED]
├── WP-01 Define and validate the outcome
│   ├── WP-01.01 Confirm requirements
│   └── WP-01.02 Test critical assumptions
├── WP-02 Create core deliverables
│   ├── WP-02.01 Produce foundation
│   └── WP-02.02 Complete first end-to-end demonstration
├── WP-03 Prove quality and readiness
│   ├── WP-03.01 Verify quality
│   └── WP-03.02 Prepare handover
└── WP-04 Deliver and operate
    ├── WP-04.01 Release / deliver
    └── WP-04.02 Measure and maintain
```

Keep the WBS deliverable-oriented: every work package produces a named output, not a vague activity bucket.

## 3. Decomposition rules

1. Divide by coherent outputs and responsibility boundaries, not arbitrary document headings.
2. Give every deliverable one accountable home (no duplicate ownership).
3. Include design, provisioning, proof, handover, and change management where needed.
4. Stop splitting once a task is independently executable, reviewable, and locally estimable (2–4 levels usually suffice).
5. Name consistently: verbs for tasks, nouns/outcomes for deliverables, functions for components.
6. Preserve stable `WP-xx` IDs across updates and note retired IDs in the change log.
7. Map every high-level WBS output to a component or requirement.

## 4. Component / workstream contract

Use this compact schema on consequential work packages and handoff boundaries (skip all seven fields on tiny tasks):

```markdown
### WP-02 — Example work package

**Purpose:** Why this part exists.  
**Inputs:** Requirements, data, materials, approvals.  
**Outputs:** Exact artifact, working capability, or completed event.  
**Owner:** Role, person, or `Unassigned` (never invent names).  
**Boundary:** What this package does NOT own.  
**Depends on:** WP-01.02; external approval X.  
**Done when:** Inspection, rehearsal, test, review, signature, or metric.
```

## 5. Interface map

Show only material boundary crossings, using real names when known:

| From | To | Hand-off / interface | Evidence | Failure response |
|---|---|---|---|---|
| Research | Design | Approved constraints | Signed brief | Reopen decision |
| Design | Production | Approved specification | Versioned artifact | Change review |
| Production | QA | Testable deliverable | Inspection or test result | Correct and retest |
| QA | Handover | Accepted package | Gate checklist | Hold delivery |

## 6. Dependencies and proportionality

Distinguish **hard dependencies** (cannot start/finish without prior output), **soft dependencies** (can proceed with rework risk), **external gates** (permits, approvals, supplier lead times), and genuinely **parallel work**. Never fabricate day counts; when the user supplies a fixed date, work backwards from it and expose uncertainty.

Trace every major work package back to an outcome, constraint, or risk, with a named output, location/recipient, downstream consumer, proof, phase, and owner. Remove or defer orphans. Scale depth to project complexity: a short tree for solo work, full interface maps only for multi-party systems.
