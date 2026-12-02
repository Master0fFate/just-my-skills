# Independent first-use review

Use this focused procedure when discoverability or task completion merits a first-use pass. The [task template](../assets/first-use-task.md) and [shared review report](../../../assets/ui-review-report.md) are optional; use the [shared quality loop](../../../references/quality-loop.md) for evidence and status. An agent walkthrough is a simulation, not research with actual users.

## Set up safely

Use an isolated preview, a fresh test session and role, a test account, and synthetic or disposable data. Confirm write actions cannot send real messages or invitations, charge cards, or alter shared production records; use an existing sandbox or simulation for external effects. Never reset or reseed a shared database for convenience. If safe writable state is unavailable, exercise only the safe read-only portion and mark blocked steps UNTESTED. A disabled or mocked submission does not prove persistence.

## Give a goal, not a path

When delegation is available, give an independent reviewer a fresh context containing only the starting URL or artifact, role, starting situation, goal, information a real user would know, safe access and boundaries, and relevant device or viewport. For example, ask them to reserve an available room for four tomorrow morning, not to open a named menu and click specified controls. Keep evaluator-only completion criteria separate.

During the first pass, permit only the rendered user-visible interface, visible controls, and accessibility tree. Withhold source and architecture, private state, network responses, hidden routes, builder explanations, intended click paths, suspected defects, and expected findings. If file access cannot be technically restricted, say the reviewer was instructed to use the interface only; do not claim enforced isolation.

If an independent reviewer is unavailable, perform a self-review and identify it as such. If browser access is unavailable, perform a static review of available artifacts and mark interactive behavior UNTESTED. Do not invent browser actions, screenshots, or observations.

## Observe and distinguish evidence

Record the build or revision, URL or artifact, role, viewport, fixture, goal, visible actions, expectations prompted by the interface, actual results, consequences, and reproducible evidence. Look for discovery, language, selection and consequences, feedback, invalid input and recovery, and task completion. A confusing step may matter without a technical failure; do not invent emotions or speak for a user population.

Separate **OBSERVED** behavior from **INFERRED** risk and **UNTESTED** paths. A screenshot can support a hierarchy or labeling finding, not keyboard operation, save behavior, loading, or recovery. A visible success message is evidence of visible feedback; if durability matters, verify the result independently at the appropriate safe boundary, such as finding it after reload, and report that evidence separately. If this is unsafe or unavailable, mark durable completion untested. Distinguish tool failure from application failure.

Rank findings by user impact using the shared quality loop. For authorized build or repair work, fix verified in-scope causes; for review-only work, provide findings and proposals without product edits. After a fix, repeat the affected step and neighboring transition with comparable input, record the new version and outcome, and broaden checks when shared navigation, tokens, or state logic creates risk. A code edit or passing build alone does not close a usability finding.
