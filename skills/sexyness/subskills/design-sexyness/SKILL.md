---
name: design-sexyness
description: Top-tier UI/UX craft for anything a person will look at or click — web pages, app screens, dashboards, landing pages, forms, components, design systems, HTML/React/Tailwind/SwiftUI/Flutter code, Figma-style specs, or design critiques. Use whenever asked to build, style, redesign, polish, review, or critique an interface, or before writing front-end markup or styles, even if the user never says design or UX. Covers product direction, reference flows, visual and information architecture, components, and design review.
---

# design-sexyness

Make interfaces **usable first, delightful second, and consistent throughout**. Design for the audience and their task, not a showcase thumbnail. The entrypoint owns visual and information architecture craft; follow the selective references and domain routes only when relevant.

## 1. Mindset

- Make the purpose, next action, current state, and consequences clear at a glance. Polish earns trust; it cannot substitute for usability.
- Pick a coherent personality from the audience and brand, then align type, color, spacing, imagery, components, and copy. Consistency beats novelty.
- **Progressive disclosure:** defer secondary detail until it is useful, not essential actions, risks, status, or labels. People must be able to find and understand what they need to act safely without uncovering a hidden prerequisite.
- **Information scent:** use specific, familiar labels and meaningful groups that predict the destination or result; show current location and a clear way back. Test the labels against actual tasks, not designer intent.
- **User-visible graceful degradation:** when a capability fails or is unavailable, state what is affected honestly, preserve useful available work and drafts, and offer a practical next step. Never imply success or fresh data that is not available. For system-level guarantees, route to architecture below.
- Apply reversible filters, previews, and low-risk settings immediately; show the result and offer reset or undo. Require deliberate review/commit for purchases, sending, destructive or consequential changes; preserve drafts.

## 2. Workflow

1. Identify audience, devices, task, constraints, content, and the primary action on each view. Name a one-line personality.
2. Sketch hierarchy and grouping in grayscale with plausible real content. Establish clear navigation and information scent before decoration.
3. Set reusable type, spacing, color-role, radius, elevation, and motion tokens before building components. Respect an existing design system and brand.
4. Design default, hover, focus, active, disabled, loading, empty, error, and success states as applicable; include long text, missing media, and zero/one/many items.
5. Implement responsive layouts and semantic controls. Check the actual experience, then explain the two or three non-obvious decisions and any unverified assumptions.

For a new product surface or substantial redesign, use [product direction and reference flows](references/intent-and-flows.md): turn priorities into visible rules, then reuse or build one complete example of the main task, including completion and recovery. A direction-only request stops at the brief and acceptance criteria; a review returns findings without edits. A small repair needs only the relevant steps.

## 3. Visual and interaction craft

- Keep the type scale small. Reuse one style per role across sections. Before adding a font size, try changing weight or contrast.
- Make the main headline the most prominent heading. Reserve the largest heading size for it and give peer headings the same visual rank.
- Leave room around the main message and primary action on the first screen. Move competing buttons, awards, quotes, logo rows, and extra product shots below the fold when they crowd the hero.
- Use a shared spacing scale. Give equivalent sections the same top spacing at each breakpoint. Leave more space between groups than within them.
- Align headings and body copy to shared grid columns. At each breakpoint, check that peer headings start on the same edge rather than drifting section by section.
- Keep text and controls level, including buttons. Reserve rotation for an occasional visual accent that directs attention.
- Choose a typeface for the brand, language coverage, and reading density. Use system type only when the platform or design system calls for it, not by default. Keep body text left-aligned with readable line lengths and labels concise and specific.
- Build a neutral palette with semantic roles and a deliberate interaction accent. Measure contrast in each theme; never rely on color alone for meaning.
- Make affordances and state obvious. Use visible form labels, specific verb-plus-object action labels, actionable errors, and clear current navigation. Avoid placeholder-only labels and filler copy.
- Give each view a clear primary action, and make secondary actions visually quieter without making them hard to find.
- Fit field widths to the expected input, group related fields, and retain entered values on validation errors.
- Let content drive card and navigation structure; previews should contain the facts people need to decide what to open.
- Empty states should explain what belongs there and offer a relevant next action when one exists.
- Reserve image dimensions, use appropriate licensed assets and crops, and provide useful missing-image behavior. Avoid fabricated claims and decorative assets that compete with the task.
- For a bounded custom scroll region, measure actual overflow on its scroll axis: below **3 CSS px**, prevent scrolling and scrollbars; at **3px or more**, enable native scrolling. Recalculate on size changes, respect platform scrollbar settings, and keep keyboard, touch, and wheel access. Reserve trailing space for content and focus ink; if that cannot be guaranteed, fix the layout or preserve native access. Do not hide unrelated horizontal overflow. See the [scroll threshold recipe](references/css-recipes.md#scroll-threshold).
- The [20 named anti-template rules](references/visual-craft.md#anti-template-rules) are exclusions by default across all recipes. Exceptions require an explicit request or established brand requirement, never just a premium look; accessibility is non-negotiable.

## 4. Accessibility baseline

- Use semantic elements and associated visible labels; give icon-only controls accessible names, meaningful images appropriate alt text, and headings a logical order.
- Provide visible focus, logical keyboard order and operation, appropriate overlay dismissal and focus return, and functionality that does not depend on hover. Respect reduced motion.
- Check text contrast at least **4.5:1** (large text at least **3:1**) and UI components and meaningful graphics at least **3:1** against adjacent colors. Pair color with text, icons, or patterns.
- Target **44×44px** touch areas with adequate separation. Allow text resizing and reflow at 320px without losing content or controls.
- Link errors to their fields and explain how to recover. Keep status and feedback available to assistive technology where needed.
- Preserve keyboard and focus behavior when adapting a component library; do not trade working semantics for novelty.

## 5. Selective references and owner routes

Read only the section needed; no full reference read is required for the common path.

- [Visual craft](references/visual-craft.md): hierarchy, grids, typography, color, depth, components, microcopy, personality, implementation tokens, and the named anti-template policy.
- [CSS recipes](references/css-recipes.md): component and scroll implementations. Adapt to the project and apply the anti-template policy before copying.
- [Visual tuning](references/visual-tuning.md): compare repeated visual or token choices on the actual component. For one-off changes, edit the existing token directly.
- [Smoothness](../smoothness-sexyness/SKILL.md): perceived latency, optimistic UI, and existing motion guidance; coyote time, hitstop, and impact frame are optional expressive motion techniques, not default UI requirements.
- [Architecture](../architecture-sexyness/SKILL.md): system graceful degradation, liveness, deadlock freedom, and linearizability. Design owns the honest user-visible degraded experience above.
- [Performance](../performance-sexyness/SKILL.md): measuring responsiveness-related latency and verifying performance rather than guessing.
- [Code](../code-sexyness/SKILL.md): vacuously true claims and local concurrency. For realistic difficult input, use [UI data stress](../code-sexyness/references/ui-data-stress.md) to exercise actual components through existing fixture boundaries.
- [Accessibility](../accessibility-sexyness/SKILL.md): targeted accessibility work or conformance checks, separate from the baseline above.

For provenance only, see the [Design With Intent source notes](references/design-with-intent-sources.md).

If present, `scripts/palette.py` generates tints, shades, tinted grays, and contrast checks from a primary color: `python3 scripts/palette.py "#3E8EF4"`. Otherwise use the manual palette method in the visual reference. Check actual foreground/background pairs, not just generated colors.

## 6. Review checklist — run before shipping

- [ ] Inspect the rendered interface: purpose, primary action, current state, grouping, and important consequences are apparent; labels predict destinations. Essential actions, risks, status, and labels are not hidden by disclosure.
- [ ] Exercise reversible changes and undo/reset; verify consequential actions require appropriate review and drafts survive. Simulate relevant failures and check the honest, useful degraded state.
- [ ] Check hierarchy, spacing, real content, responsive layout, long text, missing assets, and empty/error/loading states. Check custom scroll thresholds below and at 3px, resize, and focus visibility if used.
- [ ] For a meaningful discovery or task-completion review, run an [independent first-use pass](references/first-use-review.md) when a fresh reviewer and safe preview are available. Record a self-review or static review as such.
- [ ] Measure contrast of actual pairs in applicable themes; test keyboard navigation, focus, semantic labels, touch targets, text resize, 320px reflow, and reduced motion on the implemented UI.
- [ ] Review the applicable named anti-template rules and justified exceptions; verify no accessibility regression. Record checks actually performed, results, and what remains untested rather than claiming success from guidance alone.

### Evidence to report

- Identify the views, viewport sizes, themes, and input methods actually checked.
- Report measured contrast pairs and outcomes where relevant; distinguish automated checks from manual experience.
- Note which failure, loading, empty, long-content, and scroll-boundary states were exercised.
- State any blocked or untested checks, observed defects, and material accessibility risks.
- Explain intentional deviations from existing tokens, component conventions, or named anti-template rules.
- If a check could not be run, describe it as unverified, not passed.
