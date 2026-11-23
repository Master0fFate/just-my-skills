# 01 — Structural Method: Build the Project Before the Schedule

This is the core planning method. A good plan has an explicit **anatomy** and a **work breakdown**. Visuals must reflect real relationships, not serve as decoration.

## 1. Classify the project without forcing a template

| Question | What it determines |
|---|---|
| What is the final observable outcome? | Definition of completion |
| What is being created/changed/run? | Product, process, event, research, organization, physical object, service |
| What must exist for the outcome to work? | Project anatomy / component map |
| What actual outputs will be saved, delivered, installed, or handed over? | Deliverable and folder tree |
| What work creates those outputs? | Work breakdown structure |
| What must happen before another part can succeed? | Dependency map |
| Who approves, supplies, performs, or uses the work? | Role and interface map |
| What is uncertain or externally controlled? | Validation tasks and risks |

Start with what is known. Mark missing information **Assumption** or **Open decision**. Avoid a large questionnaire unless user requests one.

## 2. Three different trees, three different jobs

### Project anatomy: *what the project consists of*

```text
PROJECT SYSTEM                              [PROPOSED]
├── Outcome / experience
│   ├── Primary workflow
│   └── Failure / exception path
├── Core capability / workstream A
├── Core capability / workstream B
├── Support and quality system
└── People, decisions, and operations
```

- Parts should be mutually clear and collectively cover the outcome at the chosen level of detail.
- Show boundaries and interfaces: who consumes whose output; what happens across the boundary.
- Architecture can mean software modules, manufacturing stations, research stages, an event operation, or team processes.
- If a piece has no role in the final outcome, question its inclusion.

### Deliverable and filing tree: *what artifacts exist and where they belong*

```text
project/                                    [PROPOSED DOCUMENT STRUCTURE]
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

For **software** projects use realistic code/asset/test directories (but do not invent specific libraries or files without need). For **physical**, **event**, and **research** projects this may mean documentation, drawings, permits, inventories, protocols, vendor files, exhibits and reports; include a separate site/venue/workstation tree if it makes the outcome clearer. If there's no meaningful digital file hierarchy, a deliverables tree without file paths is fine.

Each artifact should have: **owner**, **purpose**, **where it lives**, **upstream input**, and **verification** when it matters. Proposed files must not be presented as existing. No speculative tree of 100 empty folders.

### WBS: *what work has to happen*

```text
WORK BREAKDOWN STRUCTURE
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

The WBS is **deliverable-oriented**: each work package creates a named output, not just an activity category. Do not put a status label that implies real completion unless evidence exists.

## 3. Decomposition rules

1. Divide by **coherent outputs and responsibility boundaries**, not by arbitrary document headings.
2. No overlap: a deliverable has one accountable home (others may contribute).
3. No missing work: include design, provision, proof, handover, and change management as appropriate.
4. Stop splitting when a task is independently executable, reviewable, and small enough to estimate locally.
5. Do not over-engineer: 2–4 levels are usually adequate. Deep trees are justified only for real complexity.
6. Apply consistent names: action for tasks; noun or outcome for deliverables; function for components.
7. Stable `WP-xx` IDs are helpful in complex work; preserve IDs through updates and note deprecated IDs in change history.
8. Keep different hierarchies aligned: each high-level WBS output should map to a component or meaningful project requirement.

## 4. Component / workstream contract

Use this compact pattern for important parts, especially handoff points:

```markdown
### WP-02 — Example work package

**Purpose:** Why this part exists.  
**Inputs:** Requirements, data, materials, approvals.  
**Outputs:** Exact artifact, working capability, or completed event.  
**Owner:** Role, person, or `Unassigned` (no invented name).  
**Boundary:** What this package does NOT own.  
**Dependencies:** WP-01.02; external approval X.  
**Proof:** Inspection, rehearsal, test, review, signature or metric.
```

Do not repeat all seven fields on tiny tasks. Use them where decisions or handoffs can fail.

## 5. Interface map

Identify what crosses boundaries. This applies to any domain.

| From | To | Hand-off / interface | Evidence | Failure response |
|---|---|---|---|---|
| Research | Design | Approved constraints | Signed brief | Reopen decision |
| Design | Production | Approved specification | Versioned artifact | Change review |
| Production | QA | Testable deliverable | Inspection or test result | Correct and retest |
| QA | Handover | Accepted package | Gate checklist | Hold delivery |

Write real names if known, not these generic placeholders. Show only significant interfaces.

## 6. Dependencies and phase design

Separate:
- **Hard dependencies**: cannot start or complete until an earlier result exists.
- **Soft dependencies**: could proceed, but risks rework.
- **External gates**: permits, approvals, supplier capacity, third-party data.
- **Parallel work**: safe to do while another deliverable advances.

```text
Feasibility proof
      │
      ├──> Main deliverable build ──> Verification ──> Handover
      │
      └──> Supporting assets ────────┘
```

No fabricated day counts or project-critical path claims. When a fixed date is user-provided, build backwards from that constraint and make uncertainties visible.

## 7. Traceability check

For major work packages, ask:
- Is it required by an outcome, a constraint, or a risk?
- Does it create a named output?
- Where does the output live or who receives it?
- What depends on this output?
- What confirms success?
- Which phase and person/role owns the task?

If none of the outcomes needs a work package, remove or defer it. If an outcome has no producing work package, fill the gap.

## 8. Keep architectural choices proportional

Use a full interface table or RACI only for complex multi-party work. Use a short tree for simple personal projects. A plan is a navigation system, not a museum of planning frameworks.
