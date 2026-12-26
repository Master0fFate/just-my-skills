# Verification and readiness

Contents: [State discipline](#state-discipline) | [Record a useful check](#record-a-useful-check) | [Choose checks that match the claim](#choose-checks-that-match-the-claim) | [Compare before and after](#compare-before-and-after) | [Readiness gate nuances](#readiness-gate-nuances)

## State discipline

Use the three state axes defined in `SKILL.md` (Evidence, Checks, Actions) without
blurring them:

- **Evidence levels:** State the exact layer verified. Reading source code does
  not verify runtime behavior; a screenshot verifies visible text, not a hidden
  workflow; a simulated user is not a research participant.
- **Check designations:** Mark each check required or optional before judging
  its result, and explain any later change. Never convert `blocked` or
  `not-tested` into `pass`, and never mark a required check `not-applicable`
  merely because it is hard to run — record the real reason when it truly sits
  outside scope.
- **Action vs. proof:** A completed patch can still be `changed-unverified`.
  Mark an action `verified` only after its acceptance check passes; keep the
  finding open if the check fails or cannot run.

## Record a useful check

Record the check ID, linked criterion and finding, tested revision or artifact,
environment, method, expected result, actual result, status, and evidence
location. Include commands and exit codes when applicable. Keep logs concise
and remove secrets. For a manual review, state the material and property checked.

Example acceptance criterion: "With an empty input list, the summary command
returns zero and exits successfully instead of raising an exception."

Avoid vague criteria such as "make it clean" or "make it production-ready."
Define the observable result required for this scope.

## Choose checks that match the claim

**Software behavior:** use focused tests for the changed logic, integration
checks at relevant boundaries, and an end-to-end core workflow run when
possible. Static checks, builds, and manual inspection are supporting evidence,
not interchangeable proof.

**Usability and appearance:** inspect the rendered experience and exercise the
specified task and recovery path. Use real representative users when the claim
requires user evidence; keep heuristic reviews distinct from user tests.

**Documents and designs:** check both source content and rendered output —
links, calculations, references, consistency, and final layout as relevant.

**Data and experiments:** check data integrity and reproducibility. State the
dataset, method, settings, and uncertainty. Label hypothetical results clearly.

**Operations and viability:** test the process safely and check real outcome
records where available. Define an experiment when adoption evidence is missing;
do not claim market validation from a quality review.

## Compare before and after

Capture a baseline when possible and separate pre-existing failures from new
ones. After a change, rerun the relevant check, inspect adjacent behavior, and
review the final diff or artifact to confirm scope.

When a full test suite cannot run, report the checks that did run, the missing
coverage, and the effect on the verdict. A passing subset does not become a
passing full suite. Do not blame an unexplained failure on the environment.

When no baseline exists, report the observed after-state without claiming a
measured improvement. Use comparable workloads and settings for performance
comparisons, and never claim a percentage gain without valid before-and-after
data.

If a change causes a regression, fix it or revert only that change when safe.
Preserve unrelated user work and report any unresolved regression.

## Readiness gate nuances

Apply the 4-level readiness order from `SKILL.md` (`Not ready` → `Insufficient
evidence` → `Ready with limitations` → `Ready`) strictly to the named milestone
and inspected scope, not the entire future project:

- **Blocking criteria:** A failed required criterion, an unresolved
  milestone-blocking P0/P1 issue, or a known material regression triggers
  `Not ready`.
- **Missing proof:** If nothing proves `Not ready`, any required criterion that
  is `blocked`, `not-tested`, or only `inferred` forces `Insufficient evidence`.
- **Excluded items:** A justified `not-applicable` item is excluded from the
  required set, not counted as a pass. An empty required set never justifies
  `Ready` — define meaningful criteria or report `Insufficient evidence`.
- **Scope changes:** A user-approved scope change can narrow the milestone; name
  the new scope and exclusions explicitly, and never mask a blocker under a
  softer verdict.
- **Delivery vs. adoption:** Separate technical or delivery readiness from
  adoption evidence. A tool ready for a limited pilot with unknown user demand
  is not verified ready for commercial launch.
