# Product direction and complete reference flows

Use this guidance when product direction or a reusable flow is needed; scale it to the request rather than creating a separate mandatory workflow. The [design brief](../assets/design-brief.md) and [flow specification](../assets/flow-spec.md) are optional records. Follow the existing [design entrypoint](../SKILL.md) and project conventions.

## Ground direction in evidence

Inspect the supplied brief, relevant product, design system, and available project decisions. Distinguish **stated** requirements from **observed** product evidence and **assumed** provisional choices; keep sources beside decisions. A prior implementation is not necessarily a permanent policy. Do not invent research, values, or earlier decisions, and do not block a new project for lack of history.

Use the existing strategy or brief as the source of truth when available. A clear new user instruction can change it: explain material conflict, update the relevant decision when authorized, and leave unrelated strategy intact. For a small task, a compact working note may suffice.

Name the primary user, task, promised outcome, scope, and evidence of success. Translate the few priorities relevant to the task into observable rules with a trigger, design choice, and result. For example, instead of “trustworthy,” specify that submission shows the result and next action together, while failure preserves input. This is an example, not a prescribed style. Identify meaningful tradeoffs and out-of-scope work: density versus explanation or brand expression versus stable comparison may change the interface. Use evidence to choose a default; ask only when the answer is necessary, and never represent an assumption as user approval.

## Specify the whole task

Map entry, information needed, user action, visible feedback, next state, success, and recovery. A confirmation alone need not prove a durable result: where persistence matters, specify how the result can be found again, and separately verify it when safe. Preserve work and provide a practical retry or alternative on failure.

Select or build a complete reference flow appropriate to scope, using realistic content, existing components and tokens, and original product-suitable layouts and assets. Specify page-level hierarchy, action placement, navigation, density, feedback, and responsive behavior—not just a component catalog. Include applicable loading, empty, error, success, permission, and narrow-screen states; make interactions work to the level needed for the task.

Keep a small reference index at the point of work: route or artifact, state selectors or fixture, token and component source, reviewed version, supported widths, and acceptance checks. Update it when the reference changes. Retain a current screenshot or other visible record where available and inspect wide and narrow supported layouts. A screenshot demonstrates appearance, not interaction or persistence.

When a meaningful direction is uncertain, compare two materially different low-cost compositions or hierarchies using the **same content and task**. Judge them against the brief, record why one was chosen, and preserve established product language unless change is requested. External references may inform principles, not copied brand assets or a dependency on their infrastructure.

Another builder should be able to identify the user and task, governing rules and tradeoff, reference flow and states, and evidence required for success. For checks and reporting, use the [shared quality loop](../../../references/quality-loop.md); the [shared review report](../../../assets/ui-review-report.md) is optional.
