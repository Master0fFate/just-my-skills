# Foundations

## Semantic roles

The canonical values live in `../assets/borderless.css`. Reference roles rather than introducing literal component palettes.

| Role | Token | Use |
| --- | --- | --- |
| Canvas | `--bl-canvas` | Page background |
| Card | `--bl-card` | Independent floating panel; resolves to tint or solid fallback |
| Inset | `--bl-inset` | Darker compact panel or noninteractive grouping |
| Raised | `--bl-raised` | Dialogs, popovers, elevated content |
| Material tints | `--bl-card-tint`, `--bl-inset-tint`, `--bl-raised-tint` | Theme-aware alpha fills |
| Solid fallbacks | `--bl-card-solid`, `--bl-inset-solid`, `--bl-raised-solid` | Unsupported blur, reduced transparency, increased contrast |
| Blur | `--bl-panel-blur`, `--bl-backdrop` | Panel blur budget and active backdrop-filter |
| Microcontrol | `--bl-control`, `--bl-control-hover` | Floating control tint without nested blur |
| Glow | `--bl-glow`, `--bl-icon-glow` | Selective control elevation and icon light |
| Elevation | `--bl-shadow-card`, `--bl-shadow-raised` | Diffuse exterior depth |
| Primary text | `--bl-text` | Headings, names, body content |
| Secondary text | `--bl-text-secondary` | Supporting facts |
| Muted text | `--bl-text-muted` | Less prominent but still readable facts |
| Input | `--bl-field`, `--bl-field-text` | Identifying control fill and its content |
| Neutral action | `--bl-action`, `--bl-action-text` | Primary button or selected pill |
| Focus | `--bl-focus` | Offset keyboard indicator |
| Status | `--bl-success`, `--bl-warning`, `--bl-danger`, `--bl-info` | Meaningful text and symbols |

Card, inset, and raised fills are organizational surfaces, not identifying input fills. Do not substitute one for `--bl-field` just because it looks quieter.

## Material stack and pairings

Build scene → tinted blur panels → floating microcontrols → crisp foreground → selective glow. The scene can use static local SVG stars and ambient gradients. A panel is a translucent tint plus backdrop blur, not a shiny gradient. Do not blur a viewport-sized overlay or apply backdrop blur again to controls inside an already blurred panel.

- Text roles are candidates for canvas, card, inset, and raised surfaces in either theme, subject to composited contrast checks.
- Status foregrounds require the same contextual checks. Include a word or meaningful symbol, not color alone.
- Action text belongs on action, action-hover, and action-pressed fills. Do not reuse inverse text on quiet buttons.
- Field text belongs on the field fill. Labels, help, and errors remain outside the field on an ordinary surface.
- Quiet actions use ordinary text on a floating control tint; hover and press change its fill. They do not need a second backdrop filter.
- Focus uses an offset outline against an ordinary surrounding surface, not a thin inset ring against the field fill.
- Do not nest a field inside an action-colored region. Remap and measure any pairing outside these combinations.
- Chart categories need separate accessible encodings: labels, markers, patterns, or direct values. Do not stretch the status palette into an unlabeled chart legend.

There is no scene-independent contrast table for translucent surfaces. Evaluate the composited brightest and darkest regions behind each text/control, including hover, theme changes, media changes, and fallback modes. Alpha compositing combines the tint and backdrop; calculate relative luminance from the resulting color, not from the uncomposited tint token. Browser sampling remains necessary for blur, imagery, and native controls.

If contrast fails, increase the panel tint's coverage, simplify or darken/lighten the local scene, strengthen the foreground, or use the solid fallback. Do not claim blur, glow, or a text shadow fixes contrast. Keep all foreground text crisp: no `filter: blur()` and no opacity on content ancestors.

## Contrast requirements

Normal text needs at least 4.5:1. Large text needs at least 3:1: at least 24 CSS px regular or 18.667 CSS px bold. Do not round an 18px bold label into the large-text category.

Necessary control boundaries and state indicators need at least 3:1 against adjacent colors. A borderless field's identifying fill is such a boundary. A very faint fill cannot identify the input simply because the label is readable.

A text button does not inherently require a visible hit-area boundary. Its text, necessary state information, and focus indicator still need sufficient contrast. Hover fill is not a substitute for keyboard focus.

Do not lower the opacity of a whole disabled group. Even where inactive controls are exempt from contrast criteria, instructions and reasons for unavailability remain useful information.

## Spacing and grouping

Use `--bl-space-1` through `--bl-space-8`: 4, 8, 12, 16, 24, 32, 48, and 64px equivalents in rem units.

- Use 4–8px between a label and its help or control.
- Use 12–16px between tightly related rows or actions.
- Use 24–32px within cards and between distinct groups.
- Use 48–64px for major page sections when space allows.
- At narrow widths, reduce padding before reducing type or targets.
- Align related baselines and edges. A new background is not the default grouping tool.
- Avoid cards around individual text nodes; use a heading and stack. Independently actionable microcontrols may float inside panels without another blur layer.

## Type

Use the local system font stack. No network font is needed for this system.

The scale is `--bl-text-sm` at 0.875rem, `--bl-text-base` at 1rem, `--bl-text-lg` at 1.25rem, and `--bl-text-xl` at 2rem. Body line height is 1.5; headings use 1.2. Keep readable body lines near 45–75 characters.

Use regular body weight, semibold labels, and bold headings. Avoid tiny uppercase metadata and gratuitous tracking. Short labels can be 1–3 words; complete error instructions are more important than a word-count rule.

Allow labels, buttons, navigation, and values to wrap. Avoid fixed block sizes on text containers, except minimum target sizes. Truncation requires a real way to access the full value; a hover-only tooltip is insufficient.

## Geometry and density

Cards use `--bl-radius-card` at 28px; smaller cards may use `--bl-radius-compact` at 24px. Small media or grouped containers use `--bl-radius-small` at 16px. Buttons and small interactive pills use `--bl-radius-pill`.

These are rounded rectangles made with `border-radius`, not true squircles. Native checkboxes and other platform controls may retain their native geometry.

Comfortable density defaults to a 44px minimum interactive target (`--bl-target`). A compact visual row can still reserve a 44px action target. Do not reduce text and target sizes together merely to fit more rows.

WCAG 2.2 AA target-size minimum is 24×24 CSS px, with defined spacing, equivalent-control, inline, user-agent, and essential exceptions. Assess the actual exception; it is not a blanket exemption for icons or desktop UIs. Prefer 44px without claiming that 44px is the AA requirement.

## Elevation, motion, and layers

Use `--bl-shadow-card` for independent panels and `--bl-shadow-raised` for temporary raised content. Use `--bl-glow` and `--bl-icon-glow` selectively for control depth and luminous icons. Ordinary text rows need neither their own shadow nor their own panel.

Shadows express depth, not a necessary control boundary. Forced-colors mode removes them; meaningful structure must remain without them.

Motion tokens are `--bl-duration-fast` at 120ms and `--bl-ease` for explicit color transitions only. Do not animate filters, shadows, stars, or particles; avoid `transition: all`, autoplay, decorative looping, and press-scale effects. No permanent `will-change`, polling, or canvas scene rendering. Reduced motion removes transitions and nonessential movement separately from transparency preferences.

Layer tokens are `--bl-z-base` (0), `--bl-z-sticky` (10), and `--bl-z-popover` (20). Native modal dialogs use the browser's top layer, not an arbitrarily huge z-index. Coordinate these values with the consumer's established layer scale.

## Reflow and direction

Build narrow-first. At 320 CSS px, columns stack and actions wrap; no content or focus indicators should be clipped. At 200% text size and 400% browser zoom, retain text, controls, labels, and reading order.

Use `minmax(0, 1fr)` grid tracks, `min-inline-size: 0` on flex/grid children, `max-inline-size: 100%` on media, and `overflow-wrap: anywhere` for long identifiers. Never hide overflow on a card merely to preserve its radius.

Use logical padding, margin, size, and text alignment. Test a long translated label and `dir="rtl"`; do not manually reverse semantic DOM order. Only inherently two-dimensional content, such as a data table, may need a labeled local scroll region.

## Theme parity and exceptions

Match hierarchy and usable states across light and dark using theme-aware tints, foregrounds, and the same geometry. Do not fade essential text. Unsupported backdrop filters stay solid; supported browsers enhance surfaces with a 16–24px starting blur. Surface defaults to System with no root `data-transparency` attribute: OS reduced transparency restores solid surfaces and removes blur/glow. Solid (`data-transparency="reduce"`) always requests that fallback. Glass (`data-transparency="glass"`) is an explicit, explained opt-in overriding only OS reduced transparency. Increased contrast and forced colors still win, and Glass never bypasses unsupported-filter fallbacks. The standalone Glass preview explicitly starts in Glass; consumers default to System. Explain the precedence beside the native Surface select and expose an event-driven status near Appearance when System reduces transparency.

The no-border rule forbids decorative boundaries, not focus, meaningful strokes, or system rendering. In forced colors, use system foregrounds, backgrounds, borders, and native controls. Never apply `forced-color-adjust: none` to preserve the slate palette.

See [contrast minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), [non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html), [target minimum](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html), and [forced colors](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors) for the underlying requirements and exceptions.
