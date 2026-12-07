# Design language

## Contents

- [Visual target](#visual-target)
- [Apply the style across a product](#apply-the-style-across-a-product)
- [Color and light](#color-and-light)
- [Type](#type)
- [Layout and density](#layout-and-density)
- [Shapes and motifs](#shapes-and-motifs)
- [Images, icons, and charts](#images-icons-and-charts)
- [Texture and motion](#texture-and-motion)
- [Adapt to the platform](#adapt-to-the-platform)
- [Control variation](#control-variation)
- [Source notes](#source-notes)

## Visual target

Build an application that resembles a precise electronic instrument from an imagined 1980s future. Use the bundled `visual-anchor.png` frame as the visual starting point: deep black, bright red emitted light, tall geometric letters, horizontal stripe bands, and spare composition. Keep the red bloom and light trails clearly visible. A dark palette alone does not meet the target.

Treat this as a specific dark expression of cassette retrofuturism. Preserve the reference's clear geometry and strong contrast as the design expands into a complete product. Use the broader cassette-futurist family to guide panel structure, labels, and controls. Keep the red electronic identity as the default.

Carry these six cues through the default result:

1. Establish a deep black or charcoal field with clearly bounded display regions.
2. Organize content into aligned instrument panels with illuminated edges or rails.
3. Give short major titles tall, narrow, angular or segmented lettering.
4. Build horizontal rhythm with signal bands, stripe bars, rules, and aligned readouts.
5. Give the main display visible red phosphor bloom and horizontal light bleed.
6. Put a fine static scan-line texture in display fields. Keep reading text and exact data sharp.

Geometry and type provide the structure. Light and CRT texture complete the intended identity. Apply both. The normal view must show all six cues at normal viewing size. An explicit effects-off mode must preserve all content and controls, but it is not the default visual target. Use [crt-treatment.md](crt-treatment.md) for the effect layers and their intensity.

## Apply the style across a product

Use the same visual rules on the main screen, detail views, settings, forms, dialogs, loading states, and mobile layouts. Make the same action and state look consistent throughout the application.

| Surface | Apply the visual language |
| --- | --- |
| Application shell | Use a luminous display header, an aligned navigation rail or bar, illuminated outer frames, and a clear active marker. Keep panel interiors stable. |
| Product or editorial page | Use a large phosphor title, horizontal signal composition, visible static screen texture, and enough dark space to separate the light. |
| Data workspace | Use a compact CRT header or status rail around sharp rows, tabular numbers, clear units, and accurate chart marks. |
| Form or settings view | Use a moderate illuminated frame and short display heading. Keep labels, fields, focus, selection, and validation sharp. |
| Media application | Frame source content with the display treatment. Keep the source image, playback controls, and working canvas faithful. |
| Mobile application | Keep one clear luminous heading, a short signal band, and visible static texture in a simple vertical layout. |
| Diagram or chart | Apply the palette and type to accurate geometry. Keep axes, legends, and values clear. |

Use normal product words. Label actions with their actual result, such as “Save,” “Export,” or “Play.” Add equipment labels or serial numbers only when the product has that information. Do not invent terminal messages, telemetry, machine status, or control functions to make the screen look technical.

## Color and light

Use the bundled theme tokens as the source for exact colors. Assign each color a stable role before styling components.

- Use black and charcoal for the canvas and broad panels.
- Use a warm, light neutral for body text and important values.
- Use a quieter neutral for secondary text only when it remains readable.
- Use red for the brand accent, primary action, and selected location.
- Keep semantic success, warning, and error states distinct through text, icons, shape, and color.
- Keep red brand emphasis separate from the meaning of an error. Add explicit error wording and a distinct error marker.

Keep the canvas dark enough to separate luminous regions. Give the main display enough red area and bloom to establish the style at first view. Use less light on secondary panels and keep reading layers crisp. A screen with many equally bright red controls has no useful hierarchy.

Build glow with a sharp bright core, a near red halo, and a wider soft red bloom. Add a horizontal light trail in the main display region. The core must remain clear. A single faint shadow that disappears at normal size is insufficient. Use strong light on the hero or main display, moderate light on panel edges, and low light around reading surfaces. Keep body text, input values, chart marks, and keyboard focus free of blur.

Check colors in their actual state and background. Include hover, active, selected, focused, disabled, and validation states. A palette name or a bright appearance does not establish sufficient contrast.

## Type

Use three type roles. Load at most two new font families by default. Use a system mono font for the third role unless the application already has a suitable font.

| Role | Treatment | Limits |
| --- | --- | --- |
| Display | Tall condensed geometric sans, upright capitals, angular joins or segmented strokes | Use for a short page title, product name, or major section. Apply a sharp core and visible phosphor bloom to the main display title. |
| Reading and controls | Clear sans with normal letter width and familiar shapes | Use for paragraphs, navigation, buttons, forms, and help. |
| Numeric and technical detail | Tabular numbers; optional readable mono | Use for measurements, time, identifiers, and actual code. |

Give the display role clear character. Look for tall proportions, angular joins, and deliberate open or segmented strokes. A normal sans title in uppercase is insufficient. Use custom cuts only in a short title that remains readable and retains an accessible text name. Keep long headlines in the reading family when a condensed face becomes hard to scan. Use a short display heading nearby to keep the visual identity.

Use normal sentence case for body text, labels, and actions. Use capitals and moderate tracking for brief section labels. Keep tracking close to normal for paragraphs and long navigation labels. Never force Latin letter spacing rules onto a writing system that does not use them.

For web output, start with 16–18 CSS pixels for reading text and 16 for editable field text. Use at least 14 for button and form labels. Use 13–14 for useful metadata, table headings, and status labels. Keep dense table content at 14 or larger by default. These are design defaults, not formal accessibility thresholds. Honor larger user settings and native scalable text styles. Do not reduce useful text to 10 or 11 pixels to make the screen look technical.

Use real font weights and widths. Avoid horizontal transforms that distort letters. Avoid text shadows on body text. Keep numerals stable when values change.

Reuse suitable fonts already present in the project. If a new font is needed, verify its license and the permitted embedding method before bundling it. Use a licensed local font or a system fallback when remote font access is absent. Do not make the application depend on an external font request to remain usable.

Test the actual language and content. Include accented letters, punctuation, currency symbols, long names, and any required non-Latin script. Use a compatible fallback per script. Let the visual character come from spacing, rules, and color when the display font has limited coverage.

## Layout and density

Use a regular spacing scale and shared alignment lines. Align headings, panel edges, labels, values, and actions to a small set of columns. Keep enough empty space to separate tasks.

Use rectangular modules with clear display headers and calm interiors. Build a continuous console or signal composition from a few useful regions. Match panel boundaries to meaningful content groups. A marketing page can use a large type band, a wide working product panel, and strong section dividers. Do not start from the usual centered startup headline, floating chip illustration, three equal feature cards, and rounded pricing tiles. Use cards only when distinct objects or tasks need them.

Keep one clear primary action per task region. Use a change in fill, a left rule, a small marker, or a label to show the active location. Apply emphasis consistently.

Choose density from the task. Use compact rows for experienced users working with many records. Use more space for reading, first use, touch, or a focused workflow. Keep labels and touch targets usable in each mode.

Let content define the page height. Avoid forced full-screen layouts for long documents. Restrict scrolling to inner panels only when the workflow benefits from it. Avoid nesting multiple scroll areas on a narrow screen.

## Shapes and motifs

Use square or lightly rounded corners. Keep the same radius rules across related components. Preserve native control shapes when platform behavior depends on them.

Use horizontal signal bands as the main motif. Add at most one supporting motif, such as a registration mark or aligned label plate. Tie motifs to a real region, heading, or active state. Phosphor glow, scan lines, and illuminated frames are required display treatments; they do not count as extra motifs to remove.

Use parallel bars with equal thickness and deliberate gaps. Keep them visible at the final size. Give a main band enough width to establish horizontal rhythm. Make small-screen versions shorter and simpler while keeping a visible group of bars or repeated lines. A lone thin divider cannot replace every signal band in the view.

Use corner cuts sparingly on large decorative frames. Do not clip focus outlines, text, menus, or interactive hit areas. Keep the accessible control box intact even when a decorative layer has an unusual shape.

Keep decorative strokes visually separate from functional outlines. Make input borders, focus rings, and selection markers clear enough to read as controls. Never make a decoration resemble a clickable button unless it works.

## Images, icons, and charts

Use images that support the product's task. Retain the natural colors of product photos, artwork, maps, and evidence when those colors carry information. Put the retro treatment in the frame and surrounding interface. A stock 3D chip, floating glass tile, or generic hardware render cannot supply the style in place of CRT surfaces, lettering, and signal composition. Prefer a useful product display or original technical graphic when it explains the product.

Use one consistent icon family with clear geometry and stable stroke weight. Prefer familiar icons for common actions. Add visible text where an icon may be ambiguous. Keep tiny icon details simpler than large decorative marks.

Use sharp chart lines, clear axis labels, and low-contrast grid lines. Distinguish series by more than color where necessary. Keep data points, values, and chart scales accurate. Reserve glow for optional emphasis outside the data marks; it must not change the apparent width or value of a series.

Use vector or native layout methods for exact shapes, controls, icons, and charts. Use generated images only for suitable decorative or illustrative content. Keep task information as real text.

## Texture and motion

Use a fine static scan-line texture by default in the main display and selected panel fields. It must be visible at normal size without making the content noisy. Start with a 3–4 CSS pixel repeat and low-opacity dark lines, then inspect the rendered result. Use a slight vignette or a fine grain only when useful. Put texture on its own layer behind sharp content. Keep reading areas, source media, and data marks clear. See [crt-treatment.md](crt-treatment.md) for the layer order.

Use short motion to show a real state change. Favor a small translation, a controlled reveal, or a brief brightness change. Keep control feedback immediate.

Use a logo-style light sweep only for an optional brand moment. Keep it brief, non-blocking, and separate from task completion. Do not make a user wait through a boot sequence to use the application.

Respect reduced-motion settings. Stop nonessential movement and keep the final state visible. Retain static phosphor glow, static scan lines, horizontal bleed, and illuminated frames. These effects do not require animation. Avoid repeated flicker, flashing, noisy glitch loops, continuously scrolling scan lines, and continuous glow pulsing.

Keep motion off small body text. Do not blur the interface during normal use. Make every important state understandable in a still image.

## Adapt to the platform

Translate roles and proportions into the target platform's native styling system. Reuse its navigation, focus, keyboard, text scaling, and accessibility behavior. Do not reproduce web CSS mechanics in a platform that has a better native control.

On small screens, reduce the area and count of decorations before reducing text size. Keep a strong luminous heading, a short signal band, and static screen texture in the main display. Stack modules in task order. Keep the active state and primary action easy to find. Support long text and text scaling without clipping.

For print, use a pale neutral field, dark text, firm rules, and a darker red accent. Remove glow and dark atmospheric backgrounds. For a user-requested light view, use the same light roles. Retain dark CRT display inserts if they fit the request; otherwise use sharp segmented headings and signal bands without glow. These are explicit adaptations, not reasons to remove the required effects from the default dark view.

## Control variation

Use the dark red theme unless the user asks for a different palette or the current product has a stated palette requirement. When changing the accent, keep the same contrast roles, hierarchy, typography, and visible emitted-light treatment. Treat amber, green, and cyan as explicit variants, not automatic additions.

Keep this style focused. Avoid adding purple-pink sunset gradients, palm trees, large perspective grids, rain-soaked city imagery, or neon outlines around every card unless the user specifically requests those features. Avoid excessive knobs, screws, tape reels, and plastic textures when they do not help the application.

Check a finished screen at normal size and as a small thumbnail. At normal size, confirm visible scan lines, sharp glowing display letters, horizontal light bleed, readable content, and clear controls. At thumbnail size, confirm the horizontal signal structure and strong red display emphasis. A thumbnail cannot prove that the CRT texture or small text works. Remove detail that competes with the task; keep the required display cues.

## Source notes

Use these sources as visual context, not as rules that override the user's application needs:

- Treat the user-supplied Bethesda animation as the direct reference for red light, narrow geometric lettering, stripe bars, and the dark field. Adapt its visual principles to new work. Do not introduce Bethesda names or marks into unrelated products.
- Use the [Consumer Aesthetics Research Institute description of Cassette Futurism](https://cari.institute/aesthetics/cassette-futurism) for the broader 1970s–1980s angular science-fiction and hardware family.
- Use [Creative Bloq's discussion of this Bethesda logo](https://www.creativebloq.com/design/logos-icons/looks-fire-gamers-say-of-bethesdas-nostalgic-new-logo-design) for its retrofuturist context and elongated geometric lettering.
