# UI data stress: real components, synthetic cases

Use when realistic data may break a screen. Exercise the actual component and its surrounding flow, not a replacement demo. This is a focused check with existing project tools, not a reason to install dependencies, build a generic stress tool, or add arbitrary tests. The [design entrypoint](../../design-sexyness/SKILL.md) owns rendering review; use the [evidence loop](../../../references/quality-loop.md) for observed versus unassessed results.

## Establish the contract

Trace each relevant displayed field through its existing source, form validation, API and storage as applicable. Record its type, required/optional and nullable status, accepted range, formatting, units, and relationships. Check collection totals, identifiers, references, permissions, dates and media as well as text. Resolve or report disagreements between layers; do not assume a fixture is accepted because it appears in the catalog.

Find actual length limits and their units: bytes, code units, code points and grapheme clusters are not interchangeable. Derive exact-boundary examples in the stated unit. If the limit or unit is unknown, record that uncertainty rather than inventing one; use a plausible example for exploration, not a claimed maximum.

Separate **accepted-data layout** (confirmed valid values that must render) from **validation** (values confirmed invalid under the contract). Check rejection, useful errors and correction in the latter; a properly rejected value is not a layout failure. Unsupported states and unverified assumptions are exploratory or unassessed, not product defects.

## Choose and map cases

Start with [the synthetic fixture catalog](../assets/ui-fixture-cases.json). Its field names express semantic roles, not your application's schema. Select relevant cases; adapt values to actual field names, types, units, allowed locales, media and relationships. Preserve valid IDs, references, counts, pagination, permissions and required fields. Case metadata such as mock status, delay, media identifier and dimensions belongs in the test setup, not product records. Do not copy whole catalog records blindly into an API.

- Text: short and plausible long labels, unbroken identifiers, similar filenames, multiline content and literal symbols, where accepted.
- Absence: omission, null and empty string are distinct; use each only where allowed. Check empty and populated collections, one item, the actual page boundary and a justified larger count.
- Numbers and dates: zero, digit transitions, negative amounts only if accepted, currency precision and supported locale/time-zone formatting. Convert the catalog's major-unit decimal strings to the actual numeric representation without changing meaning.
- Language: accents, grapheme sequences, CJK, expanded translations and mixed direction where supported; label unsupported locale exploration as such.
- Media and state: locally simulated missing, delayed or unusually proportioned media; loading, no results, partial results, recoverable errors and denied access only as the real flow supports them. Do not weaken authorization.

Start with isolated changes to find causes, then combine compatible cases across records when useful. Add boundary and beyond-boundary values only when derived from the verified contract; place the latter in validation. Catalog examples and counts are candidates, not universal limits or page sizes.

## Inject safely and contain controls

Use the existing mock service, API adapter, component input or test data loader and existing fixtures where possible. Map synthetic values through that boundary into the real component, styles and application logic. Use isolated test records or a temporary database; never use real personal data or mutate live records. Do not call real purchase, messaging, account or other external operations. Media identifiers in the catalog are not URLs: resolve them to local synthetic assets or intercepted local responses, and prevent unintended network access. No remote service or inbox is required.

Only add a small selector if it helps the authorized task. Gate the route, data source **and** selector using the project's development/test configuration, or isolate them in a test-only server. A query parameter may choose a case after that gate; it is **not** an environment gate. Hidden buttons, obscure routes and CSS hiding are not production exclusion.

Inspect the production build or served output: verify test route and selector are absent, fixture selection cannot activate, and a fixture query parameter has no effect. Report a verification limitation if this cannot be checked; do not assert exclusion from source inspection alone.

## Observe and report

Render at the component's actual container width in context, a narrow supported width and a wider supported layout. Record viewport **and measured container width**, zoom, browser, state, case ID and steps. Check 200% browser zoom, keyboard access, relevant themes, supported languages and direction settings. Capture screenshots or equivalent evidence when possible. Check clipping, wrapping, readable full values without hover-only access, reachable actions, stable media and layout, meaningful totals, fallbacks and recovery. No screenshot or inspection alone proves behavior at unobserved widths or states.

For authorized fixes, repair confirmed issues with existing conventions and rerun affected cases plus ordinary data. In an audit, report without changing product code. Record observed pass/failure separately from inferred risk, unsupported and untested cases, and include production-gate evidence or its limitation. Use the existing report convention or the shared [UI review report](../../../assets/ui-review-report.md) when available; do not claim a case passed without rendering it. Stop once relevant risks are resolved or clearly report blockers.

## Provenance

The synthetic cases and workflow are adapted from Design With Intent's original catalog and data-stress guide. Its stated method source is [break-ui, pinned revision](https://github.com/emilkowalski/skills/blob/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/break-ui/SKILL.md); no source dataset is reproduced.
