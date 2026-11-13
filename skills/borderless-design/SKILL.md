---
name: borderless-design
description: Design and implement floating, translucent slate interfaces with tinted backdrop blur, suspended controls, crisp text, and restrained glow. Use when the user explicitly requests a floating, glass, slate, or borderless look, or asks to implement, integrate, or review this design system; not for all interface work.
metadata:
  version: "3.1.0"
---

# Borderless design

## Scope

Use this skill when the requested interface should feel suspended, softly rounded, and glass-like over an atmospheric scene. It covers visual decisions, component behavior, responsive layouts, and integration into an existing application.

It is not a framework, a replacement for an application's theme provider, or a claim of accessibility conformance. Adapt it to the product's content and supported browsers; verify the result in context.

Start with the user's task, not a gallery of cards. Preserve existing information architecture, native behavior, established components, and useful semantics.

## Route the work

- For the reference's visual evidence and adaptation rules, read [reference study](references/reference-study.md).
- For a new screen, read [foundations](references/foundations.md), then the relevant patterns in [components](references/components.md).
- For a component change, inspect its callers and existing states before using [components](references/components.md).
- For CSS, theme wiring, token migration, or Tailwind, read [implementation](references/implementation.md).
- For concrete token values and reusable primitives, use [borderless.css](assets/borderless.css). It is the only palette source.
- For a local interaction specimen, open [preview.html](assets/preview.html) directly in a current browser. It uses sibling CSS and original local SVG stand-ins, with no backend or remote runtime media. Audio comes only from a file the user selects. This Glass preview explicitly starts Dark and Glass to demonstrate the requested material; applications default to System instead.

Read only the references needed for the task, but do not skip accessibility or integration constraints that apply to the changed component.

## Workflow

1. Inspect the consumer: manifest and lockfile, theme provider, global styles, component library, callers, supported browsers, and existing interaction conventions. Do not infer a framework version or install dependencies to use this skill.
2. Define the hierarchy: page purpose, primary action, related groups, and default, empty, loading, error, and success content. Prefer spacing and alignment before adding a container.
3. Choose semantic tokens and a comfortable density. Reuse the application's theme authority; map these roles rather than creating a competing palette or provider.
4. Build semantic markup and real controls first. Wire keyboard behavior, labels, validation, status feedback, and focus management before polish.
5. Build the material stack: static scene → translucent tinted blur panels → floating microcontrols → crisp foreground → selective icon/control glow. Keep blur on independent panel roots, not every descendant.
6. Verify both themes, system theme behavior, composited contrast, long text, keyboard use, reduced transparency, reduced motion, forced colors, and narrow/zoomed layouts. Report what was checked and what remains unverified.

## Visual principles

### Floating, tinted, crisp

Use translucent slate tints and backdrop blur over a static atmospheric scene. Ambient gradients or stars belong behind the panels, not as shiny gradients on every card. Diffuse exterior shadows separate suspended groups; restrained glow may emphasize icons or an active control.

Do not add white beveled rims, rainbow refraction, glossy highlights, ornamental outlines, or blur on text. Never lower opacity on the whole content group. Unsupported blur and Solid mode use solid fallback tokens. System honors reduced transparency; explicit Glass can override only that OS preference, never increased contrast or forced colors. Functional form fields may be solid for contrast without turning the showcase into an opaque dashboard.

### Borderless is not focusless

Remove decorative boundaries, not necessary affordances. A keyboard focus indicator is mandatory: a contrasting `:focus-visible` outline, 3px thick with a 3px offset. Keep it visible outside rounded containers and scrolling regions.

Do not blanket-disable outlines. System borders and native control edges are allowed in forced colors, where shadows disappear. Meaningful chart strokes, icon strokes, selected-state marks, and error cues are allowed.

A borderless text field needs an identifying fill with at least 3:1 contrast against its adjacent surface. A faint inset surface is not an input boundary. A text button does not inherently need a contrasting hit-area boundary; its name, role, state cues, and focus still need to work.

### Hierarchy without clutter

Use one page heading, readable groups, and clear alignment. Cards mark independently useful content or a distinct task; do not wrap every label, row, and status in another card.

Use 24–36px card radii, 14–20px small-container radii, and pill action shapes. CSS `border-radius` creates rounded rectangles, not a mathematically continuous squircle.

Primary actions use a solid inverse-neutral fill. Secondary actions stay quiet or ghost-like. Quiet actions may use a translucent floating microcontrol fill without duplicating the primary action. Independent controls can feel suspended without wrapping every text node in another card.

### Equal themes

Light and dark retain the same hierarchy, spacing, legibility, and interaction affordances. Switch semantic tint and foreground roles, not whole-content opacity. Test text against the composited brightest and darkest scene regions; blur and glow never guarantee contrast.

Use semantic variables rather than scattered literal colors or repeated `dark:*` overrides. Meaningful success, warning, danger, and information accents supplement text or symbols; they never carry the only message.

## Reference map

| File | Owns |
| --- | --- |
| `references/reference-study.md` | Screenshot observations, inferred material decisions, provenance, adaptation beyond profiles |
| `references/foundations.md` | Material and text roles, scales, density, layout, composited contrast, theme parity |
| `references/components.md` | Actions, fields, native controls, cards, navigation, tables, dialogs, feedback, state behavior |
| `references/implementation.md` | CSS adoption, theme precedence, SSR, Tailwind versions, legacy migration, verification |
| `assets/borderless.css` | Canonical `--bl-*` palette and scales, scoped reusable primitives, responsive and accessibility modes |
| `assets/preview.html` | Centered profile/account/media specimen, local audio, appearance controls, validated edit dialog |

The references define usage; the stylesheet defines values. Do not copy a second palette into component examples or framework configuration.

## Acceptance checks

### Visual and content

- Translucent tinted panels with restrained backdrop blur; static ambient scene behind them, crisp content above.
- Solid fallbacks work without blur and when transparency is reduced; no beveled rims or refractive gloss.
- Cards use 24–36px rounding; actions are pills; grouping is mostly space and alignment.
- Primary and secondary actions are visibly different in both themes.
- Labels are short facts, usually 1–3 words; instructions and errors may be longer when clarity requires it.
- No placeholder-only fields, unexplained icon controls, decorative badges, missing images, or dead actions.

### Contrast and state

- Normal text reaches 4.5:1; large text reaches 3:1 at 24px regular or 18.667px bold and above.
- Necessary identifying control fills and state cues reach 3:1 against adjacent colors. Check composited scene extremes and interaction states, not the token name or a flat palette table.
- Focus is visible, offset, and unclipped; meaningful status is expressed in words as well as color.
- Default, hover, focus, pressed, selected, disabled, busy, error, and success behavior is defined where relevant.
- Disabled styling does not fade essential instructions or explanations into unreadability.

### Interaction and layout

- Every operation works with a keyboard using native or established semantics.
- Comfortable targets default to 44px. WCAG 2.2 AA's 24px minimum and its exceptions are a separate floor, not permission to shrink every control.
- At 320 CSS px, 200% text size, and 400% zoom, content reflows without lost controls or text. Only inherently two-dimensional content gets local horizontal scrolling.
- Long localization and RTL preserve order and access; flex/grid children can shrink with `min-inline-size: 0`.
- Dialogs close with Escape, contain focus while modal, and return focus to their opener.
- Loading preserves the operation's name and exposes a status; it does not invent progress.
- Surface defaults to System (no root `data-transparency`), honoring OS reduced transparency. Solid (`reduce`) always wins; explicit Glass (`glass`) overrides only OS reduced transparency. Increased contrast, forced colors, and unsupported filters always retain solid fallbacks. The labeled Glass preview explicitly selects Glass, not the application default. Reduced motion stays separate; native focus is preserved.

## Sources

- [Agent Skills specification](https://agentskills.io/specification): portable metadata and relative references.
- [WCAG text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html): text size thresholds and ratios.
- [WCAG non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html): necessary boundaries and state cues, not every button perimeter.
- [WCAG target size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html): the AA minimum and exceptions.
- [Reference profile](https://fakecrime.bio/fate): screenshot-led visual reference, not extracted CSS.
- [MDN backdrop-filter](https://developer.mozilla.org/en-US/docs/Web/CSS/backdrop-filter): transparency and backdrop-root constraints.
- [MDN reduced transparency](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-transparency): limited support requires a manual alternative.
- [MDN forced colors](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors): system colors, native behavior, and removed shadows.
- [Tailwind theme](https://tailwindcss.com/docs/theme) and [dark mode](https://tailwindcss.com/docs/dark-mode): version-specific integration in the implementation reference.
