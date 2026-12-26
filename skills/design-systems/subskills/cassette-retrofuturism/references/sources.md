# Sources and reference use

## Direct visual reference

Use `visual-anchor.png` as the closest visual target. It is an unmodified frame extracted at about 6 seconds from a user-supplied Bethesda logo animation.

Use it to inspect deep dark space, bright red emitted light, tall geometric letters, horizontal bars, horizontal light trails, and spare composition. The composition is spare; the light is clearly visible. The complete application rules, palettes, component recipes, and code in this skill are new design guidance derived from those visible features. They are not official Bethesda brand rules.

The user's later design correction made visible CRT texture and glow explicit requirements. This skill therefore requires phosphor bloom, static scan lines, horizontal bleed, and illuminated display structure in the default dark view. These application rules express that requested direction; they do not claim that every CSS effect can be measured from the reference frame.

Keep the frame inside the personal skill as reference material. It is outside this repository's MIT license; distribution permission is not established, so confirm rights before redistributing it. Do not use it as an app logo, background, icon, or product asset. Build original marks and interfaces for the user's product. The skill does not require the original video to work.

## Style context

- [Consumer Aesthetics Research Institute: Cassette Futurism](https://cari.institute/aesthetics/cassette-futurism). Use for the wider 1970s and 1980s angular science-fiction and hardware design family.
- [Creative Bloq: Bethesda's new logo design](https://www.creativebloq.com/design/logos-icons/looks-fire-gamers-say-of-bethesdas-nostalgic-new-logo-design). Use for discussion of this logo's retrofuturist context and geometric lettering.

Treat “cassette retrofuturism” as a useful combined name for this skill's specific interpretation. Do not claim it is the official name used by the original logo designer. Keep the red electronic reference as the default even though the broader style also includes pale hardware and other display colors.

## Font sources

- [Rajdhani source](https://github.com/itfoundry/rajdhani) and [Google Fonts metadata](https://github.com/google/fonts/blob/main/ofl/rajdhani/METADATA.pb). Check the current files and Open Font License before bundling.
- [IBM Plex source](https://github.com/IBM/plex) and [IBM typeface guidance](https://www.ibm.com/design/language/typography/typeface/). Use the needed family, weight, and script coverage. Retain the relevant font license.

No font files are bundled. The CSS font stacks work with local fonts and system fallbacks. A family listed in CSS is not evidence that the font loaded.

## Technical references

- [W3C: Contrast minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html). Normal text: 4.5:1; large text: 3:1. Apply the criterion's definitions and exceptions.
- [W3C: Non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html). Check meaningful visual control and graphical information against adjacent colors.
- [W3C: Target size minimum](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html). The AA criterion uses 24 by 24 CSS pixels with stated exceptions. This skill prefers larger controls for touch.
- [W3C: Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html). Support narrow or enlarged views while preserving content and function, subject to the criterion's exceptions.
- [W3C: Focus not obscured minimum](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html). Keep focused controls visible.
- [W3C: ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/patterns/). Use tested semantics and interaction patterns for custom controls.

Verify current platform APIs and project versions when writing platform-specific code. Use these references to resolve a concrete implementation question. Do not make each use of the style skill depend on a new web search.
