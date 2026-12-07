# CRT treatment

## Contents

- [The default must look like an active display](#the-default-must-look-like-an-active-display)
- [Use an intensity budget](#use-an-intensity-budget)
- [Read and load the CSS in this order](#read-and-load-the-css-in-this-order)
- [Build the layers](#build-the-layers)
- [Use the effect classes](#use-the-effect-classes)
- [Tune the effect after rendering](#tune-the-effect-after-rendering)
- [Keep motion separate from appearance](#keep-motion-separate-from-appearance)
- [Require a rendered visual check](#require-a-rendered-visual-check)

## The default must look like an active display

CRT means cathode-ray tube. Here, its visual cues are a fine screen texture and bright marks that appear to emit light.

Use the reference image to guide the light, lettering, and horizontal composition. The main display must show red phosphor bloom, fine static scan lines, horizontal light bleed, condensed geometric type, signal bars, and an illuminated frame or rail. Make these features visible at normal viewing size. A nearly invisible shadow on a plain dark page fails the target.

Use light to support a clear hierarchy. Keep a sharp letter core inside the glow. Keep body text, exact data, controls, and source media clear. CRT character does not require flicker, distorted text, a fake terminal, or a full-screen boot sequence.

## Use an intensity budget

Set the treatment by region. Do not apply maximum glow to the full page or remove every effect to make reading easier.

| Region | Setting | Visual requirement |
| --- | --- | --- |
| Hero, main masthead, or primary display | `data-crf-effects="strong"` | Clear red bloom, visible scan lines, horizontal light tails, a large condensed title, signal bars, and a luminous frame or rail. Dark space separates these features. |
| Working panels, secondary headers, dialogs, or active navigation region | `data-crf-effects="medium"` | Moderate light on selected edges and short headings. Use static texture in display fields. Keep interiors and labels clear. |
| Reading frame, dense table surround, or form surround | `data-crf-effects="low"` | A small amount of frame light. Use solid reading surfaces. Do not apply phosphor or bleed classes to paragraphs, exact data, input values, or focus rings. |
| Explicit user effects-off choice | `data-crf-effects="off"` or `.crf-crt-off` | Remove light and texture while preserving content, boundaries, and all actions. Do not use this as the normal default. |

The bundled effects are on by default. `strong` makes that choice explicit. The setting is inherited. Apply a lower setting to a child region when its task needs less light. An off wrapper overrides strong child regions.

For a dense product, a short masthead can be the strong region. For a reader, the masthead and outer frame can carry the style around a plain article. For mobile, keep the same strong signature in a smaller area. Do not replace it with a red button alone.

## Read and load the CSS in this order

1. Read `assets/tokens.json` and the generated `assets/tokens.css`. Map surface, text, accent, focus, and state roles.
2. Read `assets/cassette-ui.css` for component structure. Reuse its recipes or the project's existing component system.
3. Read `assets/crt-effects.css` for the display layers and their intensity controls.
4. Load tokens, component CSS, then CRT effect CSS. Put project-specific adjustments after them. For one HTML file, inline them in that order.
5. Inspect the rendered result. A file import or class name alone does not establish a visible effect.

Use the effect file or implement the same visual roles in the target toolkit. The component recipes are optional. The required default visual treatment is not optional.

## Build the layers

Build each display region from the back toward the user:

| Layer | Treatment | Keep clear |
| --- | --- | --- |
| Dark screen field | Deep black or dark red-black surface, with a soft edge falloff. | Do not reduce the contrast of real labels. |
| Broad light | A soft red bloom behind the main display title or signal band. | Keep broad light out of long reading surfaces and exact chart geometry. |
| Static raster | Fine horizontal scan lines and a very light vertical screen texture. | Put this behind content. Use solid content surfaces where reading would otherwise become noisy. |
| Display marks | Sharp geometric letters and bars with a near halo, a wider bloom, and short horizontal tails. | Keep the letters readable. Do not blur or stretch the actual glyphs. |
| Product content | Crisp text, values, controls, tables, media, and useful state labels. | Do not place an animated or transparent texture overlay above them. |
| Focus and overlays | Clear focus ring, menus, tooltips, dialogs, and error messages. | Do not clip them or let effect layers receive pointer input. |

Use isolated decorative layers with `pointer-events: none`. The bundled screen texture uses a pseudo-element behind its content. Do not add a page-wide overlay above text to make scan lines visible. Do not apply `filter: blur()` to an app, screen container, title element, or control. Blur only a separate decorative light layer when needed.

Keep the real focus and hit area outside decorative clipping. Use an inner shape or a separate pseudo-element for cut corners and screen edges. Do not solve an effect overflow problem with page-wide `overflow: hidden`.

## Use the effect classes

| Class | Apply it to | Result |
| --- | --- | --- |
| `.crf-screen` | A main display or selected panel field | Static scan-line texture, dark edge falloff, and a red screen field. |
| `.crf-phosphor` | A short display heading or identity word | Sharp red lettering with a bright core and layered red bloom. |
| `.crf-bleed` | The same short heading, or a separate decorative word | Adds horizontal light tails through text shadows. It needs real text; an empty span creates no text trail. |
| `.crf-illuminated` | A selected outer frame or display panel | A luminous edge and bright top rail. Do not apply it to every card or field. |
| `.crf-signal-bars` | An empty decorative element | A group of sharp horizontal bars with soft light tails. Give it `aria-hidden="true"`. |
| `.crf-scan-sweep` | An empty decorative child inside a screen | One optional, non-blocking light pass. It does not repeat. Give it `aria-hidden="true"`. |
| `.crf-crt-off` | A scope with an explicit effects-off choice | Removes the display effects while keeping the underlying content and controls. |

Use one accessible heading. Apply `.crf-phosphor` and `.crf-bleed` to that heading together when appropriate. If a separate decorative word repeats the same heading, hide only the duplicate from assistive technology. Do not replace useful text with a bitmap.

```html
<main data-crf="dark" data-crf-effects="strong" class="crf-shell">
  <header class="crf-screen crf-illuminated">
    <p class="crf-label">Project workspace</p>
    <h1 class="crf-display crf-phosphor crf-bleed">Your product</h1>
    <span class="crf-signal-bars" aria-hidden="true"></span>
    <p>Use a clear sentence to explain the main task.</p>
  </header>
  <section class="crf-panel crf-illuminated"
           data-crf-effects="medium" aria-labelledby="task-heading">
    <h2 id="task-heading" class="crf-heading">Current task</h2>
    <div data-crf-effects="low">
      <!-- Keep real content and labeled controls sharp here. -->
    </div>
  </section>
</main>
```

This fragment shows class placement. Add the product's real spacing, content, layout, and functions. Do not copy it as the layout for every application.

## Tune the effect after rendering

Use the bundled values as a start. Its strong setting uses a 4 CSS pixel scan-line repeat and several text-shadow layers, from a sharp core to a wide red halo. Inspect the screen at 100% zoom. The texture must remain fine, and the light must remain visible.

- Keep scan-line pitch near 3–4 CSS pixels for a normal desktop display. Change it only after checking the actual scale. Avoid thick black stripes across letters.
- Keep a visible near halo around large display letters and a softer outer bloom. If the title looks flat, increase the light or the size of the display region. If letters merge, reduce the halo before reducing the sharp core.
- Keep horizontal bleed weaker than the source letters. Use it to extend the direction of signal bands. Do not duplicate whole words at a large offset.
- Use a bright rail or selected frame edge to connect the main display to the working panels. Keep secondary borders less intense.
- Keep `--crf-phosphor` and `--crf-phosphor-rgb` in the same hue. The RGB variable uses space-separated channels. Use `--crf-phosphor-core` for the hot core and `--crf-screen-bg` for the field.
- Do not reduce all regions to `low` because the first attempt is too noisy. Fix layer placement and reduce local intensity. Keep the primary display at `strong` unless the user asks for less.

## Keep motion separate from appearance

The default treatment is static. No animation is needed for the screen to read as CRT. Add a one-time light sweep only when it serves a useful brand moment. Never delay a task or depend on an animation finishing.

Under `prefers-reduced-motion: reduce`, remove the sweep and other decorative movement. Keep static scan lines, phosphor bloom, horizontal bleed, and illuminated frames. A motion preference is not an effects-off preference.

Avoid flicker, flashing, repeated bright pulses, constant glitch motion, and moving reading text. In forced colors or print, use the supported plain treatment. Honor an explicit user choice to disable effects.

## Require a rendered visual check

Use the gate in [quality-checks.md](quality-checks.md). Check a wide view, a narrow view, and one important secondary state. Confirm both the visible CRT identity and the sharp content layer. A valid CSS file, a passing contrast calculation, or correct JavaScript cannot pass this visual gate.
