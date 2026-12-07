# Quality checks

Use the checks that apply to the requested output. Fix actual defects. Do not add a long user approval flow for routine visual decisions.

## Confirm the visual match

Inspect the rendered application beside `visual-anchor.png`. Use a wide view and a narrow view at normal zoom. Inspect the first visible region and at least one important secondary state. A screenshot reduced to a small thumbnail is useful for hierarchy only.

For a full screen or application in the default dark style, every row below must pass. If a cue is absent, revise the design and render it again. A strong result in one row does not make up for a missing cue in another. For a request limited to one component, check its assigned role and intensity. Do not expand the scope to add a hero or shell.

| Cue | Pass at normal size | Fail |
| --- | --- | --- |
| Phosphor light | A main display title or identity word has a sharp red core, a clear near halo, and a wider soft red bloom. The light is visible in the first view. | Red fill alone, a faint shadow that needs zooming to see, or glow only on a small button. |
| CRT texture | Fine static horizontal scan lines are visible in the main display field. They do not cover or break body text and exact values. | Flat black panels, an effect present only in CSS, or thick moving stripes across content. |
| Horizontal light bleed | Short soft light tails extend from display lettering or signal bands. The direction is clearly horizontal. | A generic radial gradient alone, random neon lines, or duplicate text that makes letters unclear. |
| Display type | Short main titles have tall, condensed geometric forms with angular joins or deliberate segments. The actual loaded type is checked. | Ordinary sans headings in uppercase, fake horizontal compression, or a font name with no verified rendered result. |
| Signal composition | Visible horizontal bars, aligned display regions, and real task labels create a clear instrument-like structure. | A standard startup-card layout with one decorative stripe added, fake telemetry, or a terminal invented for appearance. |
| Illuminated structure | A main screen frame or rail is visibly lit. Secondary display panels use less light and follow the same alignment. | Plain gray boxes across the page, equal neon borders on every control, or a stock 3D chip used as the style substitute. |
| Readable hierarchy | Main display light is strong, selected panel light is moderate, and reading and control layers remain crisp. | Every surface glows equally, labels are tiny, body text is blurred, or all effects are reduced until the page looks flat. |
| Consistency | The narrow view and important secondary states retain the same type, signal bands, and visible display treatment at a suitable size. | Mobile or dialogs fall back to a generic dark theme without the visual identity. |

For an explicit light palette, print, forced colors, or effects-off request, apply the documented adaptation instead of the dark effect requirement. Do not select one of these adaptations to avoid implementing the default treatment.

Keep these checks separate:

- Confirm body text and controls use readable type. Keep long passages out of condensed capitals.
- Check meaningful metadata and table headings at their actual size. Keep the readable type scale from `design-language.md`; do not shrink labels to create density.
- Confirm that the product's task controls its layout. Keep cards only where distinct objects or tasks need them. Keep decorative marks separate from usable controls.
- Confirm the existing brand, real content, routes, and controls remain intact during a retrofit.
- Inspect reduced motion with the static light and texture still visible. Check an explicit effects-off mode separately when one exists.

Do not approve the visual match from token contrast checks, valid CSS, DOM inspection, JavaScript tests, or asset files alone. Those checks do not show what the page looks like. If a rendered preview is unavailable, state that the visual match remains unverified.

## Confirm the product works

Exercise the main requested flow with realistic inputs. Include a relevant error or empty result. Check navigation, keyboard actions, editing, filters, and persistence when those features exist.

For a retrofit, compare these results with the baseline. Verify existing identifiers, storage keys, routes, data relationships, and handlers where the change could affect them. Use the project's relevant existing tests. Add a check only when it resolves a concrete risk.

Treat static visuals as static when the user requests a mockup. Label prototype data and inactive controls. Do not claim an application feature works because a control looks complete.

## Confirm readability and access

- Check normal text against its real background at 4.5:1 or better. Check large text at 3:1 or better. Use the normal-text target when uncertain.
- Check meaningful control boundaries, focus indicators, and data marks at 3:1 against adjacent colors where the relevant criterion applies. Keep decorative dividers distinct from required boundaries.
- Pair state color with text, icons, line styles, or shape. Brand red alone must not mean an error.
- Keep keyboard focus visible, unclipped, and unobscured. Keep the order logical. Verify dialog entry, close, and focus return.
- Use native or tested form controls. Associate labels, descriptions, and errors correctly.
- Prefer at least 44 by 44 logical units for touch controls. Evaluate smaller web targets against WCAG 2.2 target-size rules and exceptions; do not treat 44 as the AA minimum.
- Check at 200% text size and at a 320 CSS pixel-equivalent content width where applicable. Keep controls and meaning usable. Permit local scrolling for content that requires two dimensions.
- Check long labels, empty values, large numbers, accents, and required scripts. Use supported fonts and normal shaping.
- Respect reduced motion. Remove decorative movement and scan sweeps. Keep static phosphor glow, scan lines, horizontal bleed, and illuminated frames. Avoid flicker and repeated bright pulses in every mode. Keep loading and state meaning visible as static text.
- Check forced-colors or high-contrast mode when supported. Preserve system colors and state markers.
- Keep screen texture on its own layer behind content. Use solid reading surfaces where needed. Keep reading text, exact chart marks, field values, and source media clear.

Use the W3C links in `sources.md` for exact requirements. These checks guide implementation. They do not replace a complete accessibility assessment.

## Confirm layout and output

Inspect at least one narrow and one wide layout. Use actual project breakpoints and devices. Check that long titles, forms, tables, toolbars, and overlays fit.

Keep horizontal overflow local to a table or working canvas where needed. Keep fixed headers and action bars clear of focused content. Check touch, hover-free operation, and on-screen keyboard behavior where applicable.

Use actual screenshots or rendered pages when available. Apply the visual gate to the first view and at least one important secondary state. Check both wide and narrow layouts. If screenshot tools are unavailable, state that visual rendering and the visual match were not verified. Do not replace this check with a code-only claim.

For native output, check scalable text and system appearance. For print, PDF, or image export, inspect the exported artifact. Confirm the background, line weight, labels, and font rendering remain readable.

Check for missing assets, broken imports, stale token CSS, unintended external requests, and console errors. Keep fonts and icons licensed. Keep the reference frame out of the shipped application.

## Decide whether to finish

Finish when the requested functions work, the style is consistent, and the relevant checks pass. Keep functional, contrast, and visual results separate in the report. State any missing rendered verification. Do not claim a complete visual pass when one of the required cues is missing. Do not continue optional testing after the remaining risk is resolved.
