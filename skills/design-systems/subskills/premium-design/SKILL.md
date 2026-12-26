---
name: premium-design
disable-model-invocation: true
description: Design, implement, or review native apps and focused landing pages with near-black gradient cards, restrained typography, and gesture-driven motion. Use for a charcoal-to-black card, a Sliploom-style task pane, or an open product hero.
---

# Premium Design

Use the [card reference](references/card-reference.svg) for dark cards and panels. The upper left is just lighter than black; it fades diagonally into a black lower right. A faint outline defines the rounded corners without a bright rim or drop shadow. Let a clear heading, muted metadata, and space between rows carry the hierarchy. The example’s copy and blue link are not part of the material: keep the product’s own content and action color.

## Start here

Name the screen’s job and its one primary action. Inspect the current screen, components, and theme. Keep the product’s own identity, controls, and behavior.

- **Native app:** Read [the design system](references/design-system.md). Use [the tokens](references/tokens.json) for values and [the original desktop layout](references/seam-desktop.png) for composition only.
- **Landing page:** Read [Graphite landing pages](references/landing-pages.md). Keep the hero open; reserve the card treatment for a panel that does real work. Use the browser review in that reference rather than applying native window or gesture rules.
- **Provenance:** See [sources](references/sources.md) for reference origins and reuse boundaries.

## Native apps
1. Apply the card material to the primary pane, not the shell behind it. Keep supporting content quiet and mostly unboxed. Use one type family, a neutral ramp, and the lightest surface for the primary action. Recess editable fields into the pane so they do not look like buttons.
2. Share roles and type hierarchy across platforms, not fixed geometry. Center the card in the phone’s safe area; keep desktop actions beside one another and supporting content out of the main pane where width allows. Keep the brand outside the action pane.
3. Draw the gradient on the card itself. Native acrylic, when available, belongs to the window behind it. Keep the light theme and the solid accessibility variants; a faint decorative outline must never substitute for a visible focus indicator.
4. Follow the [fluid motion recipe](references/design-system.md#fluid-motion). During a swipe, move the whole card and update its indicator from the same live position. Keep controls aligned, let the gesture reverse or cancel naturally, and commit the new mode only when it settles. Honor reduced motion without removing feedback.

### Review the rendered app

- Check the actual app at its normal and smallest supported sizes. The heading, action, and state should read in order without clipping, extra chrome, or unnecessary scrolling.
- Check disabled, hover, and focus states, light mode if supported, and the solid fallback. Test text contrast against the final composited surface, not a token in isolation. Do not rely on color alone for status.
- Compare a phone and a desktop frame when both exist. The same diagonal fade, outline, typography, and action hierarchy should feel related without looking like a stretched copy.
- Check motion on the target device: drag slowly both ways, reverse halfway, release short, and fling. Look mid-drag for the fill and outline traveling with the controls, steady button alignment, and dots that keep up. Check the reduced-motion path too; a still frame cannot verify the transition.
- Remove any effects that compete with the primary action: no colored glass, glow, heavy shadow, ornamental cards, or animated reflections. Report what you actually rendered or exercised.
