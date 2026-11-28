# 04 — Domain Patterns: One Skill, Different Architectures

Use these patterns to choose structural views. They are **examples to adapt**, not fixed templates to paste.

## A. Software, platform, or automation

**Architecture:** actors and workflows; interfaces; application components; state/data; external services; reliability and security.  
**Artifact tree:** repo packages, shared core, platform clients, configuration, tests, documentation, deployment artifacts.  
**WBS:** feasibility → testable vertical slice → integration → quality → release.  
**Gate:** reproducible end-to-end run with correctness and failure behavior.  
**Avoid:** prematurely choosing language/framework, creating needless services, inventing code paths that do not exist.

## B. Research, study, or thesis

**Architecture:** question → hypotheses → method → sample/data → analysis → claims → dissemination.  
**Artifact tree:** protocols, ethics/approvals, instruments, raw data, clean data, notebooks/analyses, sources, draft, final manuscript.  
**WBS:** literature boundary → feasibility → instrument pilot → collection → analysis → review → publication.  
**Gate:** traceability from evidence to claim, reproducible method where applicable.  
**Avoid:** treating a desired finding as established fact; overwriting raw data.

```text
research-project/                         [PROPOSED]
├── 00-control/
│   └── MASTER_PLAN.md
├── 01-protocol/
│   ├── research-questions.md
│   └── approvals/
├── 02-data/
│   ├── raw/                              # Read-only source
│   └── processed/
├── 03-analysis/
├── 04-evidence-and-sources/
└── 05-final-report/
```

## C. Event, conference, workshop, or launch gathering

**Architecture:** attendee journey, venue, program, people, supplier chain, access/safety, communications, live operations.  
**Artifact tree:** venue maps, vendor agreements, run-of-show, contact tree, inventories, invitations, checklists, incident log.  
**WBS:** define capacity/date constraints → confirm venue/vendors → build program → rehearse → operate → close-out.  
**Gate:** timed rehearsal and readiness review, emergency fallback, supplier confirmations.  
**Avoid:** designing beautiful promotional materials before confirming critical venue or safety constraints.

```text
EVENT SYSTEM
├── Visitor experience
│   ├── Registration / arrival
│   ├── Main program
│   └── Exit / follow-up
├── Venue and physical setup
├── People and live operations
├── Suppliers and logistics
└── Contingency and safety
```

## D. Construction, workshop, physical product or installation

**Architecture:** functional breakdown, physical spaces/parts, materials, methods, interfaces, safety, commissioning.  
**Artifact tree:** requirements, drawings, permits, material schedule, supplier records, inspection results, handover set.  
**WBS:** survey → design → procurement → preparation → build/assembly → inspection → handover.  
**Gate:** measured tolerances, permit/inspection sign-off, working system demonstration.  
**Avoid:** treating estimated quantities or regulatory approval as verified. Flag licensed work and local rule checks.

## E. Business initiative or process change

**Architecture:** stakeholders, value flow, operating model, roles, systems, policies, metrics, controls.  
**Artifact tree:** business case, process maps, roles, policies, rollout materials, training, measurement reports.  
**WBS:** establish baseline → design operating model → pilot → evaluate → rollout → monitor.  
**Gate:** pilot achieves pre-agreed metric and owner accepts ongoing operation.  
**Avoid:** inventing ROI or claiming a staffing model is approved.

## F. Creative project: book, film, exhibition, game, campaign

**Architecture:** creative intent, audience, narrative/content modules, asset pipeline, production roles, review, distribution.  
**Artifact tree:** brief, references, outline/script, drafts, source assets, review notes, final masters, rights/credits.  
**WBS:** concept → prototype/sample → production → edit/QA → packaging → release.  
**Gate:** sample meets tone/quality bar; production assets complete and rights cleared.  
**Avoid:** confusing creative milestones (approve story) with file creation alone.

## G. Personal or household project

**Architecture:** goals, constraints, materials, people/roles, activities, checkpoints, maintenance.  
**Artifact tree:** short control document, costs/receipts, checklists, references, final records (if necessary).  
**WBS:** identify needs → prove feasibility → prepare → execute → verify.  
**Gate:** practical result works for its intended use.  
**Avoid:** enterprise governance, arbitrary KPIs, 12 phases, or unused folder structures.

## Hybrid projects

Many projects span domains: a physical sensor with software, an exhibition with a booking website, a study with an app, a business reorganization with staff training. Decompose the **whole** into coherent subsystems; use domain-specific subtrees inside each, and explicitly document cross-boundary interfaces.

```text
HYBRID PROJECT
├── Physical system
├── Digital system
├── People / operations
└── Integration
    ├── Interface contracts
    ├── End-to-end rehearsals / tests
    └── Acceptance / handover
```

## How to choose depth

- **Tiny** (few tasks, one owner): one architecture tree + one checklist + one proof gate.
- **Medium** (weeks, several deliverables): 3 trees, 4–7 phases, dependencies and compact register.
- **Large** (multiple teams or high-risk): work package contracts, IDs, interface map, decisions, versioned artifacts, evidence log, and parallel work tracks.

Scale according to uncertainty and impact, not just user excitement or the desire to fill pages.
