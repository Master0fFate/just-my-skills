---
name: cassette-retrofuturism
disable-model-invocation: true
description: "Build or retrofit complete applications in a cassette retrofuturism style based on dark 1980s electronic graphics: visible red phosphor glow, static CRT scan lines, horizontal light bleed, condensed geometric display type, signal bars, and illuminated technical frames. Use when the user tags this skill or requests this retro computer style for a website, dashboard, mobile or desktop app, interface, tool, game UI, design system, or existing product. Apply the style across layouts, controls, forms, content, charts, states, and motion. Keep reading text and data sharp. Support explicit light or alternate-accent variants. Do not trigger for an unrelated modern design task or a history question alone."
---

# Cassette Retrofuturism

Build a useful product with the visual character of a precise 1980s electronic
instrument. Default to the red-on-black reference: red must read as emitted
light, and the screen treatment must be visible at normal viewing size across
the full requested scope.

Apply this skill as an art-direction and implementation layer in the project's
existing framework and tooling. Keep existing product behavior intact; during a
retrofit, style the app in place instead of rebuilding it.

## Start here

Load only the references needed for the current task:
1. [design-language.md](references/design-language.md) and inspect [visual-anchor.png](references/visual-anchor.png) (if image viewing is available).
2. [crt-treatment.md](references/crt-treatment.md) — required intensity levels and layers for the default dark style.
3. [workflows.md](references/workflows.md) — pick **new build**, **retrofit**, or **design-only**.
4. [component-patterns.md](references/component-patterns.md) — relevant screens and states.
5. [implementation.md](references/implementation.md) — load `tokens.css`, `cassette-ui.css`, then `crt-effects.css` (or map roles into the host stack).
6. [quality-checks.md](references/quality-checks.md) — review the rendered result before delivery.

## Visual identity rules

- **Palette:** deep black/charcoal field, warm readable text, and strong red emitted light in the main display. Default to dark red without asking; honor explicit user light mode, alternate accents, or brand constraints while keeping typography, signal bands, alignment, and structure.
- **Type:** tall, condensed geometric display lettering with angular or segmented detail for short titles; sharp, normal-size body text and controls; readable metadata (never shrink labels to 10–11px for atmosphere).
- **Structure:** shared alignment lines, rectangular modules, illuminated display frames, fine rules, small corner radii, horizontal signal bands, and stripe bars. Choose layout from the task (reading, planning, data, media), not a default dashboard template.
- **CRT treatment (default on):** visible red phosphor bloom, fine static scan lines, and horizontal light bleed in the main display. Keep body copy, exact data, form values, and focus rings sharp; display titles keep a sharp core with bloom around the letters.
- **Copy & originality:** plain product wording, real labels, accurate states. Never copy Bethesda names, letterforms, or symbols from `visual-anchor.png`.
- **Motion & access:** static effects by default. `prefers-reduced-motion` stops movement (e.g. `.crf-scan-sweep`) while keeping static glow and scan lines. Explicit effects-off (`data-crf-effects="off"` / `.crf-crt-off`), light mode, forced colors, and print remove emitted-light effects cleanly without losing function.
- **Avoid clichés:** no purple sunsets, perspective grids, neon cities, decorative metal screws, forced terminal shells, stock 3D chips, floating glass cards, or generic startup card grids.

## Three intensity levels

| Region | Required treatment |
| --- | --- |
| Main display or hero (`strong`) | Strong red phosphor bloom, fine static scan lines, horizontal light bleed, condensed display type, signal bars, and an illuminated screen frame. |
| Shell and secondary panels (`medium`) | Moderate light on headers, active rails, or frame edges with matching static texture and horizontal geometry where space permits. |
| Reading, data, and controls (`low` / sharp interior) | Sharp text, stable colors, clear boundaries, and visible focus rings outside blur and texture overlays; the surrounding frame carries the style. |

On small screens, trim decorative area before shrinking text while preserving a visible sample of the display identity.

## Execution loop

1. Inspect existing screens, stack, component library, assets, and behavior; infer routine choices and ask only when blocked.
2. Map shared tokens from [tokens.json](assets/tokens.json), type roles, and the three intensity levels across layout, controls, content, charts, motion, and platform primitives.
3. Build one complete representative view with real controls and a secondary state; render and verify visible CRT cues, type, alignment, and contrast before scaling out.
4. Extend across all requested routes, portals/dialogs, overlays, and responsive states without breaking existing behavior.
5. Verify narrow and wide viewports, keyboard navigation, overflow, state contrast, and reduced motion at normal size (not thumbnails alone). Report changes, preview steps, actual checks, and any rendering limits.

## Resources

| Resource | Use |
| --- | --- |
| [design-language.md](references/design-language.md) | Art direction, typography, layout, motifs, motion, and variants. |
| [crt-treatment.md](references/crt-treatment.md) | CRT layers, intensity levels, composition, and safe motion. |
| [component-patterns.md](references/component-patterns.md) | Shells, controls, content, data, charts, and states. |
| [workflows.md](references/workflows.md) | New builds, retrofits, design-only work, and scope control. |
| [implementation.md](references/implementation.md) | Token mapping, web/native setup, fonts, and CSS classes. |
| [quality-checks.md](references/quality-checks.md) | Visual, functional, responsive, and accessibility review. |
| [sources.md](references/sources.md) | Provenance, rights limits, font sources, and technical standards. |
| [visual-anchor.png](references/visual-anchor.png) | Reference frame only; never ship as product artwork. |
| [tokens.json](assets/tokens.json) / [tokens.css](assets/tokens.css) | Canonical dark/light tokens, contrast pairs, and generated CSS. |
| [cassette-ui.css](assets/cassette-ui.css) | Optional scoped component recipes. |
| [crt-effects.css](assets/crt-effects.css) | Scoped scan lines, phosphor glow, horizontal bleed, illuminated frames, and signal bars. |
| [theme.py](scripts/theme.py) | Contrast checker and `tokens.css` generator. |

Validate or regenerate project token CSS from a copied skill folder (never edit the installed skill as an app side effect):

```bash
python3 scripts/theme.py
python3 scripts/theme.py --write
```

## Completion standard

Deliver working flows with consistent visual rules, sharp task content, accessible controls, and responsive layouts. A full-screen dark render must show all default cues at normal size: phosphor bloom, static scan lines, horizontal bleed, condensed geometric display type, signal bands, and illuminated structure. Fail review if the result is merely a plain dark page with a red button and generic cards. If rendering was unavailable, state that limit clearly and never claim visual verification.
