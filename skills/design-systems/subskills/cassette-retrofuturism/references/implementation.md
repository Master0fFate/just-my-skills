# Implementation

## Contents

- [Map tokens](#map-tokens)
- [Use web assets](#use-web-assets)
- [Use the component recipes](#use-the-component-recipes)
- [Load fonts](#load-fonts)
- [Map native and other platforms](#map-native-and-other-platforms)
- [Check a variant](#check-a-variant)

## Map tokens

Treat `assets/tokens.json` as the source for exact bundled values. Use the `dark` theme by default. Use `light` when requested or needed for a print/export surface. Keep existing user theme preferences working during a retrofit.

| Token role | Meaning |
| --- | --- |
| `bg`, `panel`, `raised`, `inset` | Main canvas, grouped content, raised controls, and input surfaces. |
| `text`, `muted` | Primary and secondary readable text. |
| `line` | Decorative dividers. Do not use this low-contrast role as the only control boundary. |
| `control-border` | Required field, button, and interactive-region boundaries. |
| `accent`, `accent-hover`, `on-accent` | Brand emphasis, primary action fill, and its foreground text. |
| `focus` | Keyboard focus ring. Keep an outside gap around filled controls. |
| `selection` | Selected navigation or row background. Keep a second selection marker. |
| `success`, `warning`, `danger`, `info` | Semantic state colors. Pair them with meaningful text or icons. |
| `chart-1` to `chart-5` | Data-series colors. Also use labels, symbols, or line styles. |
| `glow`, `shadow` | Display light and surface depth. Keep them separate from required contrast and data encoding. Use the effect asset for the complete layered CRT treatment. |
| `phosphor`, `phosphor-rgb`, `phosphor-core`, `screen-bg` | Emitted CRT light hue, space-separated RGB channels for layered bloom alpha, bright glyph core, and display screen backdrop used by `crt-effects.css`. Keep `phosphor` and `phosphor-rgb` synchronized when changing accent hue. |
| Shared type, spacing, radius, and motion values | Consistent product scale. Translate units to the platform. |

Keep token aliases in an existing design system when possible. For example, map its canvas role to `bg` and its text role to `text`. Avoid competing theme providers or a second set of scattered hard-coded values.

Use the palette as a starting system. Adapt density and type sizes to the task. Do not force one fixed screen size or card arrangement.

## Use web assets

Read `tokens.json`, `tokens.css`, `cassette-ui.css`, then `crt-effects.css` before adapting the web assets. Copy the tokens and CRT effect asset into the project. Use the component recipes when useful. Load tokens first, component CSS second, and effects third. Put `data-crf="dark"` or `data-crf="light"` on the application root. The CSS has no remote font, image, package, or JavaScript dependency.

Use the effect file or implement equivalent layers in the existing design system. The default must have visible CRT treatment. Importing only tokens and giving the brand a faint shadow is insufficient. Read [crt-treatment.md](crt-treatment.md) for layer order, intensity, and exact class use.

```html
<link rel="stylesheet" href="./tokens.css">
<link rel="stylesheet" href="./cassette-ui.css">
<link rel="stylesheet" href="./crt-effects.css">
<main data-crf="dark" data-crf-effects="strong" class="crf-shell">
  <header class="crf-header crf-screen crf-illuminated">
    <div>
      <p class="crf-label crf-muted">Project workspace</p>
      <h1 class="crf-display crf-phosphor crf-bleed">Your product</h1>
    </div>
    <span class="crf-signal-bars" aria-hidden="true"></span>
  </header>
  <section class="crf-main crf-stack crf-illuminated"
           data-crf-effects="medium" aria-labelledby="section-title">
    <h2 id="section-title" class="crf-heading">Account details</h2>
    <!-- Insert real, labeled product controls here. -->
  </section>
</main>
```

For a full page, scope the theme at `body` or the highest app root so the page canvas matches. If used on a nested root, keep the host page styles intact. Load the theme after a framework reset and map it into the framework's cascade layers when applicable.

For a single-file output, inline the three stylesheets in that order, or inline their relevant mapped rules. Do not leave links pointing to a skill installation path. For a build system, use its normal CSS import mechanism. Keep print, reduced-motion, and forced-colors rules in the final output. Keep static texture and glow under reduced motion.

Scope overlays and portals too. When a dialog mounts outside the theme root, put the same theme attribute on its portal wrapper or use the existing global theme provider. Give its frame medium effect intensity and keep its content sharp. Avoid a dark dialog with unthemed text or native controls.

The component CSS supplies optional recipes. If the project already uses a component library, apply its supported theme API and add isolated effect layers. Do not stack a generic stylesheet over every control. Preserve the required visible style when choosing another implementation.

## Use the component recipes

| Class family | Use |
| --- | --- |
| `crf-shell`, `crf-header`, `crf-layout`, `crf-sidebar`, `crf-main` | App structure. Use only the regions the product needs. |
| `crf-display`, `crf-heading`, `crf-label`, `crf-muted`, `crf-numeric` | Type roles. Reserve display treatment for short headings. |
| `crf-stripes`, `crf-brand-glow` | Basic bar and glow helpers. They do not provide the complete CRT treatment. Hide decorative elements from assistive technology. |
| `crf-screen`, `crf-phosphor`, `crf-bleed`, `crf-illuminated`, `crf-signal-bars` | Required default display roles: static texture, letter bloom, horizontal light tails, luminous frames, and signal bars. Use classes or equivalent native styling. |
| `data-crf-effects`, `crf-crt-off`, `crf-scan-sweep` | Strong, medium, low, or explicit off intensity; an off wrapper; and an optional one-time decorative light pass. |
| `crf-panel`, `crf-panel-header`, `crf-grid`, `crf-stack`, `crf-toolbar` | Content grouping and responsive spacing. |
| `crf-button`, `crf-button--primary`, `crf-button--danger` | Button appearance. Preserve semantic button or link behavior. |
| `crf-field`, `crf-input`, `crf-help`, `crf-error`, `crf-check` | Labeled native fields and feedback. |
| `crf-nav`, `crf-tabs` | Navigation appearance. Implement the correct link or tab keyboard model. |
| `crf-status` with `data-state` | State appearance. Supply visible status text. |
| `crf-table-wrap`, `crf-table`, `data-numeric` | Tables with local horizontal scrolling when needed. |
| `crf-reading`, `crf-dialog`, `crf-sr-only`, `crf-screen-only` | Reading width, native dialog styling, accessible text, and print controls. |

CSS provides appearance only. Implement search, filters, menus, tabs, dialogs, validation, and persistence with the application framework or native elements. An `aria-disabled` attribute alone does not stop activation. Prevent the action in code or use a native disabled control as appropriate.

Associate field labels and help text with controls. Use `aria-invalid` only for an actual error. Set `aria-current` only for the current route. For tabs, implement selection, roving focus, arrow keys, and linked panels or use a tested component. Use a native dialog or the existing dialog component for focus management.

The optional CSS uses a 48rem layout change. Adjust it when real content needs another breakpoint. Its 44px-equivalent control minimum is a design default, not a claim that every target meets a formal standard. Verify actual size, spacing, and platform guidance.

Keep long names and translated labels intact. Wrap actions and headings. Confine necessary horizontal scrolling to data tables or canvases. Use logical CSS properties so right-to-left layouts can adapt.

Keep required boundaries and focus rings visible. Do not apply a clip path or hidden overflow to the actual hit area. If a shape needs a cut corner, draw it on a separate decorative layer.

Limit reduced-motion overrides to the effects you own. Add `data-crf-decoration` only to a decorative layer whose stable final state is visible. The bundled rule removes its motion and resets opacity and transform. Do not use this attribute on a working canvas or a functional overlay.

Do not use a motion query to set `data-crf-effects="off"`, remove text shadows, or hide static scan lines. The CRT effect asset stops only the optional sweep under reduced motion. Reserve effects-off behavior for an explicit user choice, forced colors, or the print adaptation.

Inspect existing `animationend` and `transitionend` handlers during a retrofit. Keep completion logic reliable when an effect is skipped. Do not disable all app animations with a universal selector. Remove decorative motion through the component's supported mechanism and preserve functional state changes.

## Load fonts

Use the display stack as a starting point. The CSS does not include font files. Prefer a suitable licensed font already in the application. Optional starting families are **Rajdhani** for geometric titles and **IBM Plex Sans** for reading text. Inspect the result: the main display needs tall, angular or segmented letter shapes with clear character. A normal sans title in uppercase does not pass merely because a suggested family name is in CSS. Use system mono for small technical details, or the existing mono family.

Load no more than two new font families by default. Use only needed weights and script subsets. Use local files and `font-display: swap` when web fonts are added. Keep the relevant font license when bundling. Check the original font source in `sources.md` before downloading or updating it.

Without network access, use the bundled system stacks. Do not claim the custom font is present because its name appears in CSS. Inspect the actual rendered face and line breaks. Report a font substitution if it materially changes the requested appearance.

For languages outside the font's coverage, use a matching supported font or the platform text family. Keep normal shaping and letter spacing. Avoid fake condensed transforms. Let alignment, bars, and color carry the identity where needed.

For a short original identity word, a small SVG or CSS letter treatment can add geometric cuts. Keep the product name available as real or accessible text. Do not copy the reference brand's lettering. Keep longer text in actual readable fonts.

## Map native and other platforms

| Platform | Translate the system |
| --- | --- |
| React, Vue, Svelte, or plain web | Map tokens into existing CSS variables, a theme provider, or scoped classes. |
| Utility CSS | Add semantic theme values through the project's supported configuration. Keep class generation and dark-mode behavior intact. |
| SwiftUI or UIKit | Map color roles to adaptive colors, dimensions to points, and type to scalable text styles. Keep Dynamic Type, safe areas, and native input behavior. |
| Compose or Android views | Map roles into the app theme, dimensions to dp, and text to scalable sp. Preserve semantics and system navigation. |
| Flutter | Map roles into the theme and theme extensions. Preserve text scaling, focus, semantics, and platform controls. |
| Desktop or game UI | Map roles into the toolkit or engine. Verify keyboard/gamepad focus, text scale, and scene contrast. |
| Charts, documents, and presentations | Use native editable shapes and text. Adapt backgrounds for the final display or export medium. |

Do not assume the current API from memory when writing version-specific framework code. Inspect the project version and current official documentation when needed. The design system has no preferred framework.

Map the CRT layers as well as the flat colors. Native shadow, gradient, and decorative drawing APIs can provide the static screen field, phosphor bloom, light trail, and signal bars. Keep native controls and actual data outside those effect layers. If the platform cannot render one layer, state the specific limit and keep the remaining visual cues strong.

## Check a variant

The helper uses only Python's standard library. Run it from a copied package root or pass explicit file paths:

```bash
python3 scripts/theme.py --tokens assets/tokens.json --css assets/tokens.css
python3 scripts/theme.py --tokens assets/tokens.json --css assets/tokens.css --write
```

The first command checks the listed pairs and detects stale generated CSS. The second writes matching CSS only after the pair checks pass. Edit project copies rather than the installed skill.

When changing the brand accent, review `accent-hover`, `on-accent`, `glow`, and `chart-1` too. Keep semantic state colors meaningful. Recheck the rendered states after the token checks pass.

The helper measures opaque solid colors with the WCAG relative-luminance formula. It does not evaluate actual fonts, transparency, gradients, focus placement, images, chart-series separation, controls, or complete accessibility. It cannot confirm visible scan lines, phosphor light, display composition, or a match to the reference. Check those in the rendered application at normal size. Apply the separate visual gate in `quality-checks.md`.
