# Plan contract templates

Use the compact control artifact for small or inline plans, and use the focused tables below inside either compact plans or full `MASTER_PLAN.md` documents as needed.

## Compact control artifact

```markdown
# [Goal]
Outcome / beneficiary:
Done means: [observable result, not effort spent]
Scope / non-goals:
Constraints: [time, cost, tools, permissions, compatibility]
Current state -> desired state:
Recommended route / strongest alternative:
Decision reason / counter-case:

| ID | Action and output | Depends on / precondition | Owner / resource | Acceptance and evidence | Status |
|---|---|---|---|---|---|
| T1 | [specific action -> artifact] | [input or prior gate] | [owner, path/system, capacity] | [check + pass threshold + evidence location] | pending |

Critical path:
Next unblocked action:
Open assumptions / blockers:
Continue / change / stop conditions:
```

Resources include more than people: track exclusive files, shared databases, deployment targets, budgets, credentials, test environments, and scarce equipment. Name the integration owner, and sequence or isolate work competing for the same resource.

## State and action model

Use for migrations, high-risk operations, or non-obvious prerequisites.

| Action | Required state | State change | Resource consumed | Failure / recovery | Gate |
|---|---|---|---|---|---|
| Backfill new column | Backup recoverable; additive schema live | Old and new representations coexist | Database write budget; migration owner | Pause batches; retain old read path | Reconciliation finds no unexplained mismatch |
| Switch reads | Reconciliation passed; compatibility checked | New representation is authoritative | Release slot | Restore old read path | Smoke tests and error-rate threshold pass |

Rollback needs a concrete method: recovery artifact, safe boundary, trigger, owner, and verification check. Listing a destructive step in a plan never authorizes running it.

## Grounding and uncertainty

| ID | Fact / assumption | Basis and date/version | Effect if false | Cheapest check | Decision threshold |
|---|---|---|---|---|---|
| A1 | [what must be true] | [inspected source or explicit unknown] | [affected task/option] | [test or source] | [continue/change/stop] |

Prefer primary documentation, standards, original data, and maintained local contracts. Record what each source supports rather than a decorative reading list, keep disagreements visible, and check freshness where it matters. If access is missing, schedule the check and label dependent results unverified.

## Risk and change control

| Risk | Warning / trigger | Prevention | Fallback | Owner / review point |
|---|---|---|---|---|
| [failure mode] | [observable signal] | [specific safeguard] | [safe alternate route] | [who, when] |

Use if-then rules for predictable obstacles: `If [signal], then [response], and reopen [decision] if [threshold].`

Record revisions with a compact change note rather than rewriting the whole plan:

```text
Reason / new evidence:
Affected task and decision IDs:
New next action:
Changed risk / scope / acceptance:
```

Revise when constraints change, evidence invalidates an assumption, a dependency fails, a safety risk appears, or a simpler path satisfies the same contract.

## Evidence gates by deliverable

- **Code:** relevant tests, build/type checks where applicable, diff inspection, runtime reproduction.
- **Data:** schema checks, reconciliation, edge fixtures, privacy and lineage checks.
- **Research:** inspected primary sources, quote/claim match, date/context limits, competing evidence.
- **Product/design:** user task acceptance, accessibility, empty/error/loading states, measurement.
- **Operations:** restore/rollback proof, monitoring, runbook and permission checks.
- **Business:** cost model, sensitivity checks, vendor evidence, explicit go/no-go thresholds.

Record the command/method, observed result, artifact path, and limitations. For plan-only requests, label gates **planned**, not **verified**.

## Task sizing and surface

Each task should yield one inspectable result: split broad goals like "build backend" into contract-sized actions without micro-splitting routine steps. Front-load the cheapest informative test on uncertain work, and use assumption-backed ranges rather than invented exact dates. Keep one source of status (`pending`, `in_progress`, `blocked`, `deferred`, `done`) and do not create extra files solely to mirror these templates.
