# Example excerpt — Community Workshop Event

> **Example only:** Demonstrates the same planning method without a codebase.  
> **Status:** pending — proposed event; venue, schedule, and suppliers are not confirmed.

## Project anatomy

```text
WORKSHOP EXPERIENCE                       [PROPOSED]
├── Participant pathway
│   ├── Registration and communication
│   ├── Arrival and accessibility
│   ├── Workshop activity
│   └── Follow-up
├── Venue and physical setup
├── Instructors, volunteers and staff
├── Materials and suppliers
└── Safety, contingencies and close-out
```

## Artifact organization

```text
workshop/                                 [PROPOSED]
├── 00-control/
│   ├── MASTER_PLAN.md
│   ├── approvals.md
│   └── decisions.md
├── 01-venue/
│   ├── layout.pdf
│   └── access-and-safety-checklist.md
├── 02-program/
│   ├── agenda.md
│   └── facilitator-notes.md
├── 03-operations/
│   ├── supplier-register.md
│   ├── inventory.csv
│   └── run-of-show.md
└── 04-closeout/
    ├── feedback/
    └── debrief.md
```

## Work breakdown

```text
EVENT WORK                                [PROPOSED]
├── WP-01 Establish capacity and constraints
├── WP-02 Confirm venue and personnel
├── WP-03 Prepare program and materials
├── WP-04 Rehearse complete visitor journey
└── WP-05 Deliver workshop and close out
```

### WP-04 — Full rehearsal

**Inputs:** Venue plan, agenda, materials list, confirmed roles.  
**Outputs:** Tested run-of-show and issue list.  
**Owner:** Unassigned (role: event coordinator).  
**Boundary:** Covers readiness rehearsal only, not live delivery or post-event close-out.  
**Depends on:** WP-02 venue confirmation and WP-03 material readiness.

- [ ] Walk the arrival route and check accessibility against event requirements.
- [ ] Rehearse registration, activity transitions, and exit.
  - [ ] Measure transitions against the planned run-of-show.
  - [ ] Rehearse a missing supplier/material scenario.
- [ ] Record all blocking problems and name a responsible role for each.
- [ ] Update the run-of-show and repeat failed steps.

**Done when:** Critical participant transitions succeed and each remaining issue has a mitigation and an owner.

## Dependencies

```text
Capacity requirement → Venue confirmation ─┐
                                          ├─→ Full rehearsal → Delivery
Program design ─────→ Materials / staff ──┘
```

**Why this is structured well:** A physical/operational system replaces software modules. The filing tree organizes records and instructions. The WBS names work. The rehearsal gate proves readiness.
