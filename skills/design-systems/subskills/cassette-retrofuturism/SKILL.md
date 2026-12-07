---
name: cassette-retrofuturism
disable-model-invocation: true
description: "Build or retrofit complete applications in a cassette retrofuturism style based on dark 1980s electronic graphics: visible red phosphor glow, static CRT scan lines, horizontal light bleed, condensed geometric display type, signal bars, and illuminated technical frames. Use when the user tags this skill or requests this retro computer style for a website, dashboard, mobile or desktop app, interface, tool, game UI, design system, or existing product. Apply the style across layouts, controls, forms, content, charts, states, and motion. Keep reading text and data sharp. Support explicit light or alternate-accent variants. Do not trigger for an unrelated modern design task or a history question alone."
---

# Cassette Retrofuturism

Build a useful product with the visual character of a precise electronic instrument from an imagined 1980s future. Use the red-on-black animation reference as the default. The red must look like emitted light. The screen treatment must be visible at normal viewing size. Carry the style through the whole requested application.

Treat this skill as an art direction and implementation layer. Use the project's framework and the relevant build, native, chart, document, or deployment tools. Keep existing product behavior and follow the user's requested scope. Do not create a replacement application when a visual retrofit is requested.

## Start here

1. Read [design-language.md](references/design-language.md). Inspect [visual-anchor.png](references/visual-anchor.png) with an image viewer when available. Use the written description if image viewing is unavailable.
2. Read [crt-treatment.md](references/crt-treatment.md). Apply its intensity levels and effect layers. This treatment is required for the default dark style.
3. Read [workflows.md](references/workflows.md). Select **new build**, **retrofit**, or **design-only** from the request.
4. Read the relevant sections of [component-patterns.md](references/component-patterns.md). Cover the requested screens and states.
5. Read [implementation.md](references/implementation.md) before applying tokens or code assets. Load tokens, component rules, then CRT effects, or map the same roles into the current stack.
6. Use [quality-checks.md](references/quality-checks.md) to review the rendered output. Fix material defects before delivery. A code check cannot establish a visual match.

Load the reference files for the work in hand. Do not load every file or research the style again by default. Keep decisions and actions moving when the request gives enough context.

## Preserve the visual identity

- Start with deep black and charcoal, warm readable text, and strong red light in the main display region.
- Use tall, condensed geometric display lettering for short titles. Give it clear angular or segmented details. Keep body text and controls easy to read.
- Keep useful labels readable at normal size. Use the reference type scale; do not make metadata tiny to create a technical appearance.
- Organize content on clear alignment lines. Use rectangular modules, illuminated display frames, fine rules, and small corner radii.
- Build the composition around horizontal signal bands, stripe bars, and aligned readouts. Use real labels and useful groups.
- Make red phosphor bloom, static fine scan lines, and horizontal light bleed visible in the main display region. These are default style features, not optional finishing touches.
- Keep body text, exact data, form values, and focus rings sharp. Give display titles a sharp core with light around the letters. Do not blur the whole interface.
- Keep product wording plain. Use real labels, real states, and accurate data.
- Derive new marks and layouts from these principles. Keep the reference image as a visual guide. Do not copy its Bethesda name, letterforms, or symbol into unrelated products.

Use the dark red theme without asking for a palette choice. Honor an explicit user palette, light mode, existing brand requirement, or platform constraint. Keep the type hierarchy, signal bands, alignment, and display structure when the colors change. Use static effects by default. Reduced motion stops movement; it does not remove static glow or scan lines. An explicit effects-off choice, forced colors, or print can remove effects without changing content or function.

Keep the reference specific. Do not automatically add purple sunsets, perspective grids, neon city scenes, excessive metal screws, or a full terminal interface. Do not use a stock 3D chip, floating glass cards, or a generic startup-card layout as the main expression of this style. A product image can support the page; the interface itself must carry the visual identity.

## Use three intensity levels

| Region | Required treatment |
| --- | --- |
| Main display or hero | Strong red phosphor bloom, a fine static raster, horizontal light bleed, condensed display type, and signal bars. Use an illuminated frame when the region represents a screen. |
| Shell and secondary panels | Moderate light on headers, active rails, or frame edges. Carry the same static display texture and horizontal geometry where space permits. |
| Reading, data, and controls | Sharp text, stable colors, clear boundaries, and visible focus. Keep exact content outside blur and texture overlays. The surrounding frame carries the style. |

Use these levels in any product. A reader can have a strong masthead and a quiet article. A dense tool can have a compact luminous header and sharp tables. On a small screen, reduce the area of decoration while keeping a visible sample of the same identity.

## Apply the style at every level

| Level | Required treatment |
| --- | --- |
| Layout | Adapt the shell, page hierarchy, panels, and responsive structure. |
| Type | Define display, reading, and numeric roles. Verify real text and language coverage. |
| Color | Use stable surface, text, accent, focus, and semantic state roles. |
| Display effects | Use visible static CRT texture, phosphor bloom, horizontal bleed, and illuminated frames at the correct intensity. |
| Controls | Style navigation, buttons, inputs, selection, and feedback states. |
| Content | Support tables, reading views, charts, media, and task-specific content. |
| Motion | Use short feedback tied to real changes. Honor reduced motion. |
| Platforms | Translate the roles into web, native, desktop, mobile, or export formats. |

Choose the structure from the task. A reading app needs quiet text space. A planning tool needs clear task order. A dashboard needs accurate comparisons. A media tool needs a faithful working canvas. Do not impose one dashboard layout on every application.

## Default execution

1. Inspect the requested screens, repository instructions, framework, component library, assets, and current behavior.
2. Identify the main user task, content density, target devices, required states, and existing theme constraints. Infer routine choices. Ask only for a blocking missing requirement.
3. Establish shared tokens, type roles, and the three effect levels. Use [tokens.json](assets/tokens.json) as the initial palette and scale. Read [crt-effects.css](assets/crt-effects.css) after the component CSS before using or adapting its classes.
4. Implement one representative complete view. Include real controls and at least one secondary state. Render it. Check the visible CRT treatment, type, layout, and contrast before expanding.
5. Extend the treatment to all requested routes, overlays, shared components, and responsive states. Preserve existing behavior during a retrofit.
6. Check a narrow and a wide viewport, keyboard use, content overflow, real labels, state contrast, and reduced motion. Inspect actual screenshots when the environment supports them. Run the visual pass/fail checks at normal size, not only in a thumbnail.
7. Report what changed, how to view it, what was checked, and any actual limits. Deliver the requested application or design output through its normal workflow.

Keep work local or in the requested preview until the user has authorized wider publication. Follow the active build tool's delivery rules. This style skill does not add a separate approval step or grant access to accounts.

## Reusable resources

| Resource | Use |
| --- | --- |
| [design-language.md](references/design-language.md) | Art direction, typography, layout, materials, motifs, motion, and variation. |
| [crt-treatment.md](references/crt-treatment.md) | Required CRT layers, effect intensity, composition, and safe motion. |
| [component-patterns.md](references/component-patterns.md) | Appearance and behavior of app shells, controls, content, data, and states. |
| [workflows.md](references/workflows.md) | New builds, existing-product retrofits, design-only work, and scope control. |
| [implementation.md](references/implementation.md) | Token mapping, web setup, native mapping, fonts, and CSS use. |
| [quality-checks.md](references/quality-checks.md) | Visual, functional, responsive, accessibility, and delivery review. |
| [sources.md](references/sources.md) | Reference provenance, style context, font sources, and technical standards. |
| [visual-anchor.png](references/visual-anchor.png) | One frame from the user's reference video. Inspect only; do not ship it as product artwork. |
| [tokens.json](assets/tokens.json) | Canonical dark and light token values plus explicit contrast pairs. |
| [tokens.css](assets/tokens.css) | Generated, scoped web custom properties. |
| [cassette-ui.css](assets/cassette-ui.css) | Optional scoped component recipes. Adapt them to the application. |
| [crt-effects.css](assets/crt-effects.css) | Scoped screen texture, phosphor glow, light bleed, illuminated frames, and signal bars. Use these effects or an equivalent native treatment for the default style. |
| [theme.py](scripts/theme.py) | Build token CSS and check the listed solid-color contrast pairs. |

Run the token check from the skill folder when using or changing the bundled palette:

```bash
python3 scripts/theme.py
```

For project-specific changes, copy the assets and script into the project or map the tokens into its own system. Edit the project copy. Generate matching CSS with `python3 scripts/theme.py --write`. Do not edit the installed skill as a side effect of building an app.

## Completion standard

Complete the requested user flows. Make the same visual rules visible across the requested scope. Keep task content sharp and readable. Keep controls accessible and responsive. Preserve data, routes, and state during a retrofit. For a full screen or application, a normal-size rendered view must show all required default cues: phosphor bloom, static scan lines, horizontal bleed, display lettering, signal bands, and illuminated structure. For a request limited to one component, use its proper role and intensity without adding unrelated regions. State any unverified behavior or rendering accurately.

Fail the visual review if the result is a conventional dark page with a red button, a generic chip image, and plain cards. Token checks, valid CSS, and passing interaction tests do not prove style fidelity. If rendering is unavailable, deliver with that limit stated; do not call the visual match verified.
