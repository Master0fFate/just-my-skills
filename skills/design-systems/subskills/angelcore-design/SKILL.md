---
name: angelcore-design
disable-model-invocation: true
description: >-
  Build the user's angelcore look, Angel Core 2026 or dark angelcore: a
  hard-edged near-black interface with whitewashed light. Extreme chiaroscuro
  pushes subjects into clipped white and shadows into a true-black void, with
  halation, a carving key light, seeded film grain and scratches, band
  dithering, a strict duotone with at most a washed trace of color, sparse sparkle,
  cross, sigil, broken halo, and filigree ornaments, and thin tracked serif
  titles over small mono interface type. Use for websites, UI components, desktop
  tools, covers and hero art, and terminal output. Also use it for the user's
  Fate UI reference style: square corners, thin separators, bracketed actions,
  source-driven dither. Not pastel or cherub angelcore, not a generic dark
  dashboard, not neon, not rounded cards, not a fixed mascot.
metadata:
  version: "6.3.0"
  scope: "interface-first; covers, hero art, and cross-medium rules included"
  default-profile: "reference-monochrome"
  default-light: "whitewash for hero and ambient art; dither for terminal and strict binary"
  character-default: "printable ASCII for interface marks"
---

# Angelcore Design / whitewash edition

## 1. The look

**Hard frame, soft light.** Build the interface as a hard-edged black
instrument: `#050505` void, square corners, small mono type, exact alignment,
thin rules, no cages. Only where an image has a role, place a whitewashed
apparition: a subject blown to clipped white, haloed, grained, scratched, and
dissolved into the same void. The two layers never trade properties: no bloom
on a button, no cage on a photo. Read `references/look.md` for full numbers.

| Property | Rule |
| --- | --- |
| Void | Ground `#050505`; leave large empty black (half a hero can be empty). |
| Whitewash | Crush the curve so subjects clip white and midtones nearly vanish. |
| Halation | Soft halo baked into the raster asset, never on chrome. |
| Texture | Seeded grain, dust, and sparse long scratches in the dark; white stays clean. |
| Dither | Ordered marks in the transition band only (`--dither band`), not across the frame. |
| Ornament | Thin white sparkle, cross, sigil, filigree, broken halo, chain, or scratch. Max 5; at least 1 edge-cropped. |
| Voice | Thin, wide-tracked serif display title and tracked voice list; mono for all working UI. |
| Composition | Subject at an edge, title crosses the light, edges dissolve into void. |
| Carving | Hard key light from one side: one side clips white, the other drops into void. |
| Duotone | Two inks (void and light); no vivid color. At most one washed hue trace in raster art. |

**Style is not subject.** Keep user content. Never add angels, wings, halos, or
crosses to functional UI. In a hero, cover, or brand piece with no supplied
subject, at most one motif is allowed (`wings`, `broken halo`, `falling
feathers`, `gothic arch`, `thorns`, or `chains`); never reuse it as a mascot.
A supplied subject always wins.

**Generated figures are alt-goth.** Any generated girl is alt-goth or emo:
jet-black hair with a heavy side-swept fringe over one eye, heavy smudged black
eyeliner, dark lips, piercings, and a choker or cross jewelry — never a soft,
clean, or generic model. Write this into every image prompt unless a subject is
supplied.

**Clarity before copy.** Make purpose, next action, and state clear through
layout, familiar controls, and feedback. Keep UI text short and factual; keep
visible labels, accessible names, units, errors, and consequences. Never swap
useful labels for icons or remove reading content for atmosphere.

**Preserve the system, not the screenshot.** A website stays a website, a
terminal stays character cells, a component fits its host. Do not force every
request into a three-pane app or a cover. Use this skill only for the requested
look; do not pair it with a competing general design manual. Review-only
requests stay read-only. When standalone, apply this file directly and do not
claim missing helpers ran.

## 2. Profile, role, light, and tint

| Profile | Use | Rule |
| --- | --- | --- |
| `reference-monochrome` | Default web, GUI, styled terminal | `#050505` ground, neutral text levels, whitewash or dim dither art, strict duotone (washed trace allowed in art). |
| `strict-binary` | Literal black/white requested | Pixels 0 or 255 only; two design inks (`.ac[data-ac-palette="binary"]`). Antialiased text is not 1-bit. |
| `medium-native` | Print, cover, identity, non-UI | Keep the light/contrast grammar; use medium-native type and layout. |

- **Image role:** `none` (forms, dense work, errors, small components),
  `ambient` (idle workspace only), `hero` (landing, release, cover, entry), or
  `content` (diagrams, charts, product photos that must be read honestly —
  never whitewashed).
- **Light treatment:** `whitewash` for hero/ambient raster art; `dither` for
  terminals, ASCII, strict binary, and dim two-ink Fate UI marks.
- **Tint:** `neutral` by default; `cold` only when requested or required by a
  hero/cover brief. Apply `data-ac-tint="cold"` only on the `.ac` root for the
  whole view, never on a single widget.
- **Duotone and residue:** Color is off by default. When a source hue matters
  (e.g. eyes), `--residue HUE` preserves a washed trace at <= 12% saturation
  (hard cap 25%, <= 5% of art pixels) at duotone brightness. One hue per view,
  raster art only — never CSS color, text, controls, ornaments, focus, state,
  rules, or surfaces.

## 3. Priority order

1. Current user requirements, real content, and target medium.
2. Useful behavior, accessibility, and clear state.
3. The frame: geometry, type, spacing, boundaries, contrast.
4. The light: crop, whitewash, edge loss, ornament placement.
5. Optional extras: cold tint, ghost echo, vertical word, scanlines.

On conflict, make the smallest override and record it. Never drop the whole
system for accessibility, and never copy tiny or faint capture labels at the
cost of legibility.

## 4. The instrument: locked frame rules

| Area | Required default | Reject |
| --- | --- | --- |
| Corners | `border-radius: 0` on frames, inputs, buttons, tabs, menus, dialogs | Pills, soft cards, rounded chips |
| Ground | One `#050505` field, tiny surface steps | Floating gray card stacks |
| Palette | Neutral inks; words/marks carry status | Neon, hue accents, colored dots |
| Boundaries | One 1px `--ac-rule` hairline where structural | 4-sided cages around fields, buttons, chips, cards, groups |
| Type | One mono family for UI; controlled scale | Giant mono headlines, tracked paragraphs |
| Actions | Compact labels; optional brackets | Decorative dead command labels |
| State | `>`, local rule, text label, or restrained fill inversion | Color-only state, glow, motion-only status |
| Motion | Still by default; immediate feedback | Flicker, animated grain, parallax, entrance choreography |
| Depth | Flat chrome; no shadows, glass, or blur on controls | Glowing borders, blurred panels, soft shadows |

Keep text antialiasing on and native OS control behavior intact.

### 4.1 No cages

`--ac-control` (`#737373`) on `--ac-bg` reads as a white whiteboard and is a
hard failure. Read `references/no-cages.md`.

- In-page labeled fields: no box, or one 1px `--ac-rule` bottom/side hairline.
  Never a 4-sided `--ac-control` box.
- Buttons, chips, tabs, badges: no resting border; `--ac-selected` on hover;
  2px focus outline with 2px offset.
- One structural hairline between regions; do not also box children.
- Floating dialogs, menus, or tooltips may use one square `--ac-rule` outline.
- Fieldsets have no border; legends act as kickers.
- Desktop toolkits: disable native 3D bevels and sunken frames; move
  Light/Midlight/Mid away from white.

## 5. Tokens and CSS modifiers

```css
.ac {
  --ac-bg: #050505;
  --ac-surface: #0e0e0e;
  --ac-selected: #171717;
  --ac-rule: #292929;
  --ac-control: #737373;
  --ac-muted: #909090;
  --ac-text: #b8b8b8;
  --ac-strong: #eeeeee;
  --ac-white: #ffffff;
  --ac-art-ink: #222222;
  --ac-radius: 0;
  --ac-step: 4px;
  --ac-mono: ui-monospace, "SFMono-Regular", Consolas, "Liberation Mono", monospace;
  --ac-serif: "Cormorant Garamond", "EB Garamond", Garamond, "Hoefler Text", "Times New Roman", serif;
}
```

- `--ac-white`: clipped white only (display titles, sparkles, hero light); UI
  text caps at `--ac-strong`.
- `--ac-art-ink`: dim dither marks only. `--ac-rule`: hairlines, never text.
  `--ac-control`: small marks only, never resting borders.
- Cold tint tokens live in `references/tokens.json` and
  `assets/angelcore-art.css` under `.ac[data-ac-tint="cold"]`. No color tokens
  exist.
- **Scale and targets:** spacing 4/8/12/16/24/32 px; rules 1px; focus 2px with
  offset. Dense UI: 13px main, 12px metadata, 16–20px section titles, 28–32px
  rows. Website: 16px body, 24–40px titles. Serif display: 28–52px weight 300,
  tracking `0.32em` uppercase (or `0.42em` lowercase via `data-case="lower"`).
  Voice list: 13px serif, `0.22em` uppercase. Micro line: 11px, `0.3em`,
  `--ac-muted`. Contrast >= 4.5:1 for readable text, >= 3:1 for control
  identification; targets >= 24x24 CSS px (`>= 44x44` on `pointer: coarse`).
- **Bundled CSS modifiers:** `[data-primary]` (filled primary action),
  `[data-ac-palette="binary"]` (strict 2-ink `#000`/`#fff` root),
  `[data-ac-tint="cold"]` (whole-view cold root), `.ac-art[data-light="soft"]`
  (smooth scaling for whitewash), `.ac-display[data-case="lower"]` (lowercase
  display tracking), `.ac-fade[data-edge="all|bottom|stack"]` (radial, bottom,
  or mobile-stacked stage fades), `.ac-orn[data-ink="dim|faint"]`, and
  `.ac-orn[data-glow]` (3px halo for sparkles only).

## 6. Two type voices

- **Mono** is the instrument: labels, controls, metadata, code, tables, status.
- **Serif** is the voice: at most one display title (`.ac-display`), one voice
  list (`.ac-voice` / `.ac-tracklist`), one micro line (`.ac-micro`), and one
  vertical word (`.ac-vertical`) per view. Never set buttons, input labels,
  errors, or tables in serif; never track body copy.
- **Ghost echo:** optional duplicate inside the display title only (one per
  view), `aria-hidden="true"`, offset `0.06em 0.09em`, opacity `0.3`, blur
  `0.6px`:
  `<h1 class="ac-display ac-ghost">Title<span class="ac-ghost-echo" aria-hidden="true">Title</span></h1>`.
- Use system stacks unless the host already provides a licensed font; bundle no
  font files.

## 7. Light pipeline

Use `tools/whitewash.py` for hero/ambient raster art and `tools/ascii_dither.py`
for terminals, ASCII, and strict binary.

Whitewash order (one recorded seed, one JSON report):
1. Pick a permitted source; record origin/permission; crop first.
2. Grayscale and Lanczos resize to target grid.
3. Optional carving key light (`--key left|right|top|bottom`, `--key-strength 0.6`).
4. Crush (`--black 28 --white 110 --gamma 1.0`).
5. Halation (`--halo 0.7 --halo-radius 36 --halo-knee 0.7`), screened back.
6. Edge loss (`--fade radial|left|right|top|bottom --fade-strength 0.9`).
7. Seeded scratches, dust, and optional sparkles.
8. Band dither (`--dither band`, 8x8 Bayer in `[0.12, 0.88]` switching between
   band edges so gradients keep no contour; `full` for binary; `none` for 8-bit).
9. Dark-weighted grain, optional scanline comb, then `--peak` for ambient.
10. Tint: `neutral` (L) or `cold` (RGB `#04070b` to `#dfe9f1`).
11. Optional washed trace (`--residue HUE --residue-strength 0.12`, max `0.25`,
    rejected by `--dither full`).

```sh
python tools/whitewash.py source.png hero.png --seed 3 --sparkles 5 --scan-period 3 --report hero.json
python tools/whitewash.py source.png ambient.png --seed 3 --peak 0.3 --halo 0.4 --scratches 3 --grain 0.03
python tools/whitewash.py portrait.png hero.png --seed 3 --key left --residue 135 --report hero.json
python tools/whitewash.py assets/grain.png --tile 128 --seed 9
```

**Signature targets:** hero `void_share >= 0.40`, `white_share` 0.03–0.12
(higher allowed for a large blown subject while keeping void/mid limits),
`mid_share < 0.20`, `residue_share <= 0.05`. Ambient uses `--peak 0.3`
(`white_share == 0`).

**Shared rules:**
- Never overlay noise/dots on an unchanged photo; record every seed.
- Bake ambient dimming with `--peak`, never CSS opacity.
- CSS `filter: blur()` is permitted only on a duplicate art layer (`.ac-halo`)
  inside `.ac-stage` or `.ac-ghost-echo`, never on chrome or readable text.
- Whitewash hero art uses `data-light="soft"`; binary dither keeps
  `image-rendering: pixelated` and integer scaling. Ambient dither maps to
  `--ac-art-ink` on `--ac-bg`.
- If no permitted source exists, ship no image (labeled synthetic fixtures are
  for examples/tests only).

## 8. Ornaments

`assets/ornaments.svg` provides eight `currentColor` symbols: `orn-sparkle` and
`orn-sparkle-wide` are filled paths; `orn-cross`, `orn-sigil`, `orn-filigree`,
`orn-halo-broken`, `orn-chain`, and `orn-scratch` are 1px non-scaling strokes.
Embed with `<svg class="ac-orn" aria-hidden="true"><use href="assets/ornaments.svg#orn-sparkle"/></svg>`.

- Max 5 per view, varied sizes, at least 2 distinct symbols, at least 1 cropped
  by the stage edge.
- Place asymmetrically in the void or across the halo, never centered.
- Ink: `--ac-white` for 1–2, `data-ink="dim"` or `faint` for the rest;
  `data-glow` on sparkles only; never colored.
- Never under controls, over UI text, in focus paths, or in dense work views;
  always still (no twinkle); hidden in forced-colors mode.

## 9. Frame first, one job per frame

Build real content, semantics, spacing, and states with zero images first; add
art only if it earns its slot.
- **Workspace:** collapsible rails sized to content, open main region, idle-only
  ambient art.
- **Website:** normal document flow and sections, no fake terminal wrapper;
  optional `.ac-stage` hero on entry pages.
- **Hero/cover:** `.ac-stage` with edge-placed art, ground-colored `.ac-fade`
  behind copy, display title crossing the light, optional voice list/micro line,
  and void ornaments; instrument chrome resumes below.
- **Component:** ship only what the component needs; modals may keep one square
  `--ac-rule` outline.

Every frame (hero, section, or screen) does one job:
- One filled `[data-primary]` action per frame; secondary actions are plain or
  bracketed links/buttons.
- State each fact once (do not repeat hero tracklists below or repeat the brand
  name in the footer).
- Labels over sentences: cut helper paragraphs, screen subtitles, and UI
  explainers. Place one honesty marker (`[local]` / `sample`) where the user
  acts, not beside every control.
- Treat micro line, voice list, vertical word, ghost echo, and ornaments as a
  budget — cut any element that repeats the title or adds noise.
- Empty states get one line and one action. Run a delete pass after rendering.

## 10. ASCII and terminal rules

Use printable ASCII for interface marks: `> selected`, `[ok]`, `[!]`, `[ ]`,
`[x]`, `/search`, `[open]`, `+ added`, `- removed`, `... working`. Preserve
user Unicode values with a labeled display fallback if needed; never emit raw
untrusted control codes.

ASCII art ramp starts at ` .,:;ox%#@` with `rows = round(C * H / W * a)`
(`a = 0.5` start). No Braille, emoji, box drawing, patched fonts, or truecolor
required. Keep piped CLI output plain; real TUIs handle input, resize, clean
exit, and terminal restore, dropping art first when narrow.

## 11. Component and behavior contract

Read `references/components.md`. Minimum contract:
- Real semantic `<button>` / `<a>` with visible labels; brackets alone do not
  make a button.
- Current nav state, working keyboard tabs (or plain links), and full
  monochrome states (selected, focus, disabled, loading, empty, success, error).
- Controls do what they claim; mark local-only or sample scope once per view
  and never fake backend saves or replies.
- Inline `[!]` field errors retain entered data.
- Decorative art/ornaments take `alt=""` or `aria-hidden="true"` and
  `pointer-events: none`.
- Test 1440, 768, 390, and 320 CSS px, long labels, 200% text, reduced motion,
  and forced colors; never hide faults with `overflow-x: hidden`.

## 12. Build loop

Record a short brief in task notes (not as user preamble):

```text
Purpose and medium:
Profile / image role / light / tint / key side / residue hue or none:
Content and source (origin, permission, crop):
Motif (none, or one from the vocabulary):
Geometry, type, density:
Ornaments (which, how many, which one is cropped):
States and responsive behavior:
Must not add: cages, bloom on chrome, grain on text, sparkle spam, a mascot
```

1. Inspect `references/look.md` (and `references/look/` or `target-ui.png` when
   present; a user-supplied reference overrides them; never claim unseen files).
2. Build the image-free skeleton, real content, states, and narrow layout first.
3. Process art with `whitewash.py` or `ascii_dither.py`, verify signature
   numbers, and place stage layers/ornaments.
4. Render at normal size; check active state, narrow state, and no-art state
   (the bare frame must still read as this system).
5. Run available checks and report what ran vs. skipped. Never invent visual
   review, test results, or reuse [historical evidence](https://github.com/Master0fFate/just-my-skills/tree/main/docs/angelcore-design/evidence).

## 13. Release gate

Block delivery on any applicable hard failure (full rubric in
`references/quality-check.md`):
- Rounded chrome, hue/gradient/glow/blur/shadow on controls or panels, or
  4-sided mid-gray cages / native desktop bevels.
- Vivid color anywhere; residue > 25% saturation, > 1 hue, > 5% share, or any
  color outside raster art.
- Angel iconography in functional UI, > 1 motif per piece, or mascot reuse.
- Flat uncarved hero art, noise/dot overlay over an unchanged photo, unrecorded
  seed, or hero lacking clipped white / edge loss / low midtones.
- > 5 ornaments, none cropped, symmetric layout, animated twinkle, or ornaments
  touching controls/text.
- Serif UI text, > 1 ghost echo, widget-scoped tint, giant mono headlines,
  generic card grid, or fake terminal around website copy.
- Explanatory UI prose, repeated disclaimers, duplicated facts, or > 1 filled
  primary action per frame.
- Faint/blurred/tracked readable text, missing focus, clipped labels, broken
  controls, failed narrow layout, non-binary claimed 1-bit output, missing
  helpers, or unrun claimed tests.

## 14. Handoff

Deliver editable sources, source/permission notes, conversion reports with
seeds, used tokens, a concise change record, and exact check limits. Reference
images are calibration only, never product assets.

References: `references/look.md`, `references/visual-system.md`,
`references/no-cages.md`, `references/components.md`,
`references/image-treatment.md`, `references/quality-check.md`,
`references/prompt-recipes.md`, `references/tokens.json`,
`references/sources.md`, `references/reference-audit.md`.
Assets and tools: `assets/angelcore.css`, `assets/angelcore-art.css`,
`assets/ornaments.svg`, `assets/grain.png`, `tools/whitewash.py`,
`tools/ascii_dither.py`, `tools/audit.py`.
