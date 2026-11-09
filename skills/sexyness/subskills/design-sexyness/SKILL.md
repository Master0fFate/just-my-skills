---
name: design-sexyness
description: Top-tier UI/UX craft for anything a person will look at or click — web pages, app screens, dashboards, landing pages, forms, components, design systems, HTML/React/Tailwind/SwiftUI/Flutter code, Figma-style specs, or design critiques. Use this whenever the user asks to build, style, redesign, polish, "make it look good/clean/modern/premium", review, or critique any interface, OR whenever you are about to write any front-end markup/styles yourself, even if the user never says "design" or "UX". Covers hierarchy, grids and spacing, typography, color palettes, gradients, shadows, buttons, forms, cards, icons, navigation, imagery, personality, microcopy, motion, accessibility, and a final review checklist. Also use it to generate design tokens or a color palette from a brand color.
---

# design-sexyness

A complete system for making interfaces that are **usable first, delightful second, and consistent throughout**. Everything below is a decision rule with a reason attached, so you can bend it deliberately instead of breaking it by accident.

Read the **Mindset** and **Workflow** sections every time. Jump to the component sections you need. Run the **Review checklist** before you call anything finished.

If a `scripts/palette.py` sits next to this file, use it to generate tints, shades, tinted grays and contrast checks from a primary color (`python3 scripts/palette.py "#3E8EF4"`). If not, the manual method in the Color section does the same thing.

---

## 1. Mindset

- **Users don't come for the design. They come to finish a task.** The best interface gets out of the way; people notice bad design constantly and great design almost never. Design toward "invisible": attention goes to the content and the primary action, not to the chrome.
- **Ugly still loses.** Polish is a trust signal. Two screens that do the same thing are not equal if one has illegible text and a button that looks broken. Usability is the floor; polish is how people decide to trust you.
- **Every decision is an emotional decision for the audience, not a taste decision for you.** Colors, type, roundness, imagery and tone all push the product toward a personality. Pick the personality the *target user* needs (see §10), then let every asset choice follow from it.
- **Consistency beats cleverness.** One typeface, one icon set, one corner radius, one spacing scale, one shadow recipe. Inconsistency is the #1 tell of amateur work; sameness is what makes a product feel engineered.
- **Dribbble is not a product.** Showcase shots optimize for the thumbnail: oversized paddings, stacked effects, 3D everything. Real products need tighter spacing, fewer effects, and states for every element. Borrow the taste, not the specs.

---

## 2. Workflow (do this in order)

1. **Understand the problem.** Who uses it, on what device, to do what, how often? What is the single most important action on each screen? If you can't name it, you can't design the hierarchy.
2. **Pick the personality** (playful / neutral / formal, or a blend) from the brand and audience. Write it down in one line. It governs every later choice.
3. **Sketch structure in grayscale.** Rough wireframes first — black, white, grays only. Quantity over beauty. If the hierarchy doesn't work in gray, color won't save it. Use real-ish content, never lorem ipsum.
4. **Build the tokens before the screens.** Type scale, spacing scale, color palette with role assignments, radius scale, shadow recipe, motion durations. Deciding these once removes a thousand micro-decisions later and is what makes the result consistent.
5. **Apply tokens to the wireframes.** Design every state (default, hover, focus, active, disabled, loading, empty, error, success). Test components with worst-case content (long names, missing images, zero items, 10k items).
6. **Review against the checklist (§14), then explain your decisions.** A good design that nobody understands gets revised to death. State the reason behind the two or three non-obvious choices.

When you are writing code: tokens become CSS custom properties / theme objects (§13) *before* you write a single component.

---

## 3. Hierarchy and perception

The user's eye follows a predictable path. You control it with a small set of levers:

| Lever | What it does | Rule of thumb |
|---|---|---|
| **Size** | Bigger reads as more important | One clearly dominant element per screen; headline > subhead > body > caption |
| **Weight** | Bold reads before regular | Use weight instead of size when space is tight |
| **Color** | Saturated/dark pops; light/muted recedes | Primary color on the one action that matters; everything else neutral |
| **Position** | Top-left is read first (LTR cultures) | Important stuff higher and lefter; actions bottom/right |
| **Proximity** | Close things feel related | Space *between* groups > space *within* groups — always |
| **Alignment** | Aligned things feel related; the misaligned thing pops | Align to a grid; break alignment only on purpose |
| **Common region** | Things inside one box feel like one unit | Cards, panels, fieldsets |
| **Figure–ground** | Elevated/contrasting = foreground = interactive | Backgrounds stay soft and light; never let a background compete |
| **Contrast of everything** | When everything shouts, nothing is heard | Count the attention-grabbers on a screen; aim for one, tolerate two |

**The 5-second test:** squint at the screen (or blur it). You should still see: what this page is, where the main action is, and how content is grouped. If the blur shows uniform mush, hierarchy is missing. If it shows five bright blobs, hierarchy is flat.

---

## 4. Grid, spacing, and whitespace

### Column grid (desktop/tablet)
- **12 columns** is the safe default (divisible by 2, 3, 4, 6). Never 5, 7, 11.
- **Fluid grid** (columns stretch, gutters/margins fixed) for responsive content.
- **Fixed grid / max-width container** for reading and data entry: forms and articles should not stretch — a 1400px-wide input is unreadable. Typical content max-widths: text 640–720px, app content 1200–1440px.
- Gutters 16–24px; outer margins on large screens 80–180px; building the math: `(viewport − 2·margin − (cols−1)·gutter) / cols = column width`.
- Sketch the layout before choosing the grid; the content determines the columns, not the other way round.

### Spacing scale (the 8pt system, "soft" version)
- Elements don't have to *be* multiples of 8; the *space between* them does. Use **4pt base on mobile**, **8pt base on desktop**, and a scale like `4 8 12 16 20 24 32 40 48 64 80 96 128`.
- Every margin, padding and gap comes from the scale. If you keep wanting an in-between value, change the base — don't add one-off numbers.
- Mobile screen margins: **20 or 24px**. Nothing except full-bleed media, nav bars and footers touches the edge. Text never touches an edge.
- Align text to its **baseline**, not its bounding-box center, especially two text styles side by side (a heading and a link, a label and a value).

### Whitespace
- **Start with too much, then tighten.** It is far easier to compress a roomy layout than to add air to a cramped one; you'll often discover the roomy version was right.
- Whitespace is a focusing tool, not leftover canvas. Fewer things on screen = more attention on each. Resist "fill that empty space" — the empty space is doing a job.
- Use *gaps* to group: a 32px gap between field groups and 16px within them communicates structure without a single line or box.
- Too much whitespace exists: when elements stop reading as related, or users must scroll for nothing. Judge by grouping, not by a percentage.
- E-commerce trick: cut product photos out of their backgrounds ("unboxed" products) — instant whitespace and cleanliness.

---

## 5. Typography

### Choosing
- **One typeface** for the whole product unless the brand demands two. Two is twice the pairing decisions and rarely better.
- Sans-serif is the default for UI. Serifs for long-form reading or a formal/editorial personality. Scripts and display faces: headlines only, if ever.
- Requirements: legible at 12px *and* handsome at 64px; **4+ weights** (you'll need at least Regular, Medium, SemiBold/Bold); tabular figures if you show numbers in columns; good hinting / wide language support.
- If pairing two: make them *obviously* different (a geometric sans with a serif), never two similar sans. Pair by contrast or don't pair.
- Safe, excellent defaults: Inter, Geist, SF Pro/system-ui, Manrope, DM Sans, Plus Jakarta Sans, Source Sans 3 (sans); Fraunces, Newsreader, Source Serif 4, Lora (serif); JetBrains Mono, Geist Mono (mono). Tailor to personality: rounded sans (Nunito, Quicksand) = playful; high-contrast serif = luxury/formal.

### Type scale — build it by hand, not by ratio
Ratio-based scales (golden ratio, major third) leave gaps exactly where UI needs sizes most (14 → 23 is useless). Instead:
- Base (body) size **16px** (never below 14 for body; 16 for inputs on mobile prevents iOS zoom).
- Step by 2 around the base: `12 14 16 18 20`. Then by 4: `24 28 32`. Then by 8+: `40 48 56 64 72`.
- Trim what you don't use. A product rarely needs more than 7–8 sizes. Name them (`xs sm base lg xl 2xl 3xl 4xl`) so you never pick "22" on a whim.

### Line height
- Body: **1.5–1.6×** the font size. Headings: **1.1–1.3×**. Giant display text: **1.0–1.1×**. Line height shrinks as size grows.
- Keep the result an integer with the same parity as the font size (16 → 24 or 26, not 25) so text centers evenly in its box.
- Measure (line length): **45–75 characters**, ~65 ideal. Enforce with `max-width: 65ch` on prose.

### Letter spacing
- Default 0. Tighten large headings slightly (**−1% to −3%**, e.g. `-0.02em` at 32px+). Loosen all-caps and tiny labels (**+4% to +8%**). Never track body text.

### Weight and hierarchy
- Map weights to the scale: small text Regular, body Regular/Medium, subheads SemiBold, headings Bold. Bigger size ⇒ heavier weight, generally.
- **Skip a weight** when pairing heading with body: Regular + Bold, or Medium + ExtraBold. Regular + Medium looks like a mistake.
- **No Light/Thin weights under ~24px.** They're illegible on most screens.
- Prefer a smaller bold heading over a huge regular one — same hierarchy, less space.

### Alignment and rag
- **Left-align by default.** Center only short pieces (≤ 2–3 lines: hero headlines, empty states, dialogs). Centered body text is hard to read because the eye loses the start of each line.
- Watch for ugly rags (one very long line then one very short). Fix with `text-wrap: balance` on headings, `text-wrap: pretty` on paragraphs, or by nudging the container width. Avoid orphans (a single word on the last line).
- Never justify text in UI.

### Color of text
- Avoid pure black on pure white; use a near-black (`#111`–`#1F1F1F`, optionally tinted toward the brand hue) on an off-white or white.
- Three text tones are enough: primary (headings/body), secondary (supporting), tertiary/disabled. All must pass contrast (§12).

---

## 6. Color

### Vocabulary
Hue = the color. Saturation = pure ↔ gray. Lightness = black ↔ white. Tint = + white, Shade = + black. Work in **HSL** (or better, OKLCH) so tints and shades stay in the same family instead of drifting muddy.

### Rules that matter most
1. **Grayscale first.** Design the screen in black/white/gray until hierarchy works. Then add *one* color for the primary action. Then, only if needed, more.
2. **Never pure black** (`#000`) for text or shadows — too harsh. Never pure gray either: tint your grays toward the primary hue for cohesion (cool grays for blue brands, warm for orange).
3. **Most of the UI is gray.** Backgrounds, borders, text, dividers, disabled states — 90% of pixels. Build the gray ramp with as much care as the brand color.
4. **One primary color carries all interaction**: buttons, links, focused inputs, checked boxes, active tabs. Add a secondary color only for a real second system (e.g., a separate "pro" tier), not for decoration.
5. **Semantic colors** are fixed by convention: green = success, amber/orange = warning, red = error/destructive, blue = info. If the primary *is* green or red, shift the semantic hue 15–30° so it still reads "green" but isn't confused with the brand.
6. **Everything-is-colorful = nothing-is-important.** Color is an attention budget; spend it on the primary action, status, and data, not on panels and headings.

### Color psychology (for choosing a primary)
| Hue | Evokes | Natural fit | Watch out |
|---|---|---|---|
| Blue | trust, calm, security | finance, SaaS, social, health | crowded — hard to be distinctive |
| Green | growth, health, money, "go" | fintech, wellness, sustainability | collides with success state |
| Red | energy, urgency, passion, danger | media, food, sports, sales | collides with error; tiring at scale |
| Orange | friendly, energetic, creative | consumer apps, commerce, creative tools | collides with warning |
| Yellow | optimism, attention | food, travel, kids | poor contrast; harsh when saturated |
| Purple | premium, creative, mysterious | luxury, beauty, AI/tech, gaming | can feel garish if saturated |
| Black/charcoal | luxury, authority, minimal | fashion, premium hardware, editorial | cold; needs warmth from type/imagery |
| Pink/magenta | bold, youthful, playful | fashion, lifestyle, Gen-Z products | polarizing |

### Building the palette (the hand-crafted method)
1. **Primary**: pick by psychology + brand. Saturation ~70–90%, lightness ~45–55% so white text passes contrast on it.
2. **Secondary** (optional): complementary/split-complementary/analogous from the wheel — or skip it. Monochromatic palettes (one hue + tints/shades + tinted grays) are the easiest to make look premium.
3. **Semantics**: success / warning / error / info.
4. **Tints**: for each color, step lightness up by ~8–10% until near-white (5 steps). Lightest tints = backgrounds, badges, hover states.
5. **Shades**: step lightness down by ~8–10% (3–4 steps). Darkest shades = text on tinted backgrounds, pressed states.
6. **Gray ramp**: take the primary hue, set saturation to ~10–20% and lightness to ~10% for the darkest gray; step up to white in 10 steps (`gray-900 … gray-50`). Saturation 0 if you want truly neutral.
7. **Assign roles** (this is the step people skip): `bg`, `bg-subtle`, `surface`, `border`, `border-strong`, `text`, `text-muted`, `text-disabled`, `primary`, `primary-hover`, `primary-active`, `primary-subtle`, `on-primary`, plus the four semantic sets. The "60-30-10" rule is too coarse; role assignment is what makes the palette usable.
8. Name tokens by role, not by color (`--color-text-muted`, not `--gray-500`) so dark mode is a remap, not a rewrite.

### Gradients
- Use them to add depth or distinctiveness to a *few* elements (hero backgrounds, the main CTA, an app icon) — not everywhere. Many gradients = visual noise.
- **Same-hue family gradients are smooth**: start with one color and shift the hue of the end stop by ~20–30°, and/or lightness by 10–15%. Opposite hues through a gradient pass through a dead gray midpoint — avoid.
- Linear for surfaces and buttons; radial for spotlight/glow effects and 3D-ish shapes; conic almost never in product UI; mesh gradients for hero art only, sparingly.
- Subtle beats loud: a 5–10% lightness shift on a button reads as "finished", a rainbow reads as 2016.

### Dark mode
- Not inverted light mode. Background is a dark gray (`#0F1115`–`#1A1D23`, tinted to brand), never `#000` unless OLED-deliberate.
- **Elevation = lighter surface, not shadow.** Each layer up is a slightly lighter gray; white shadows look wrong and black shadows vanish.
- Desaturate and lighten brand colors a notch (saturated colors vibrate on dark). Text is off-white (`#E6E8EB`), not pure white; muted text ~60–70% lightness.
- Re-check every contrast pair; dark mode fails contrast in different places than light mode.

---

## 7. Depth: shadows, borders, surfaces

- Shadows say "this is raised and probably interactive." Put them on **cards, buttons, popovers, dropdowns, modals, drag handles** — not on text, inputs, disabled things, or static panels.
- **Soft shadows look expensive**: large blur, low opacity (**5–12%**), some Y offset. `0 1px 2px` for a raised button; `0 4px 12px` for a card; `0 12px 40px` for a modal. Harsh `0 4px 4px 25%` is the default-settings look — avoid.
- **Tint the shadow**: use a dark shade from your gray ramp or the surface's own hue at low alpha, never pure black. On a colored button, a shadow in the button's own hue (e.g., `0 8px 24px rgba(62,142,244,.35)`) makes it glow and feel premium.
- **Layer two shadows** for realism: a tight one for contact (`0 1px 2px rgba(0,0,0,.06)`) plus a wide one for ambient (`0 8px 24px rgba(0,0,0,.08)`).
- Define 3–4 elevation levels as tokens and use only those.
- Inner shadows read as "pressed into the surface" — rare; use only for pressed states or wells, never for inputs (confusing).
- Borders are the quieter alternative to shadows: `1px` in `gray-200`-ish works for cards on flat/minimal personalities. Pick borders *or* shadows per surface type, not both, and keep it consistent.
- Corner radius is a personality dial: `0–4px` sharp/serious, `8–12px` friendly default, `16–24px` soft/playful, pill for chips/tags. Nested radii: inner radius = outer radius − padding, so concentric corners look right.

---

## 8. Components

### Buttons
- **Hierarchy by job**: CTA (the one conversion action on a landing page) > Primary (the main action in a flow: Continue, Save) > Secondary (the alternative: Back, Cancel) > Tertiary (situational: Share, Bookmark). One primary per view. Visual weight follows the hierarchy: filled → outline/soft tint → ghost/text.
- **Sizing**: height **40–48px** default (36 compact, 56 for mobile CTAs; never under 40 on touch). Horizontal padding ~**24–32px** or 1.5–2× the font size. Mobile forms: full-width primary. Text **14–16px**, Medium/SemiBold. Icon + label improves scannability; icon-only is fine only for universally known icons (search, close, settings).
- **Tap target ≥ 44×44px** including invisible padding, even if the visual is smaller (icon buttons, text links).
- **Radius consistent** across every button in the product. Match it to inputs.
- **Every state**: default, hover (lighten/darken ~6–8% or lift shadow), focus-visible (2px ring, offset 2px, in primary color), active/pressed (darker, shadow removed, optional 1px translate), disabled (reduced opacity 40–50% or gray fill, no shadow, `cursor: not-allowed`), loading (spinner replaces label; keep width stable).
- **Pairs**: primary on the right, secondary on the left (reach for right-handed thumbs; reading order ends on the action). Don't show "Back" on step one.
- **Labels are verbs that say what happens**: "Create account", "Save changes", "Add to cart" — not "Submit", "OK", "Yes". For consequential/irreversible actions (charges, deletions), say it in the label: "Complete purchase — $49", "Delete project". Add helper text below if the consequence isn't obvious.
- Destructive actions: red *outline or text* style by default; filled red only inside a confirmation.

### Forms
Goal = completion rate. Every rule serves that.
- **Cut every field you can.** Ask only what the task needs; defer the rest to later ("complete your profile").
- **Visible labels above the field**, always. Placeholder-as-label disappears on typing and fails accessibility; use placeholders only for format hints ("MM / YY").
- **Field width matches expected input**: ZIP/CVC/date fields short; name/email full width. Group short fields on one row (expiry + CVC).
- **Inputs look like inputs**: a rectangle with a 1px border, white/subtle fill, same radius as buttons. A white box with a drop shadow reads as a card or button — don't.
- **Single column.** Multi-column forms break scan order. Exceptions: tightly related short fields (first/last, city/state/zip).
- **Mark optional, not required.** "(optional)" after the label beats asterisks. If everything is required, say so once at the top.
- **Semantic groups** with extra vertical gap or a subheading: identity / contact / address / payment.
- **Inline, real-time validation** on blur (not on every keystroke for most fields); success and error states both; errors in plain language with a fix ("Password needs 8+ characters"). Never reload and wipe the form.
- **Explain sensitive fields** with a hint or an (i) tooltip: why you need a phone number, what happens with the address.
- **Long forms (5+ fields) → steps** with a progress indicator. Same length, lower perceived effort.
- **Social / passkey / magic-link sign-in** where feasible — the shortest form is no form.
- **States for every control**: default, hover, focus (ring + border in primary), filled, error, success, disabled, read-only.
- Controls by data type: **radio** for 2–5 mutually exclusive options (visible, no extra click); **select/dropdown** for 6+ (add type-to-filter for 15+ and show a scrollbar); **checkbox** for multi-select inside a form that gets submitted; **switch** for instant-effect settings that need no submit; **slider** for imprecise ranges, always paired with numeric inputs; **segmented control** for 2–4 view modes.
- Checkbox/radio visual size 20–24px with 44px tap area; the label is clickable too.

### Cards
- A card is **a preview of a page**: list everything about the thing, then keep only what helps the user decide whether to click. Title, image, 2–4 decisive facts, one action (or none, if the whole card is the action). Ingredients lists and full descriptions belong on the detail page.
- **Must look clickable**: slight elevation (soft shadow or border), hover lift (`translateY(-2px)` + bigger shadow) or border color change, cursor pointer. The whole card is the hit area; secondary actions inside (heart, menu) stop propagation.
- **Design the variants**: list/compact, grid, featured/large, skeleton (loading), and the mobile version.
- **Test with hostile content**: 60-character titles (truncate at 1–2 lines with ellipsis, or clamp), missing image (placeholder with icon in `gray-100`), zero/one/many items, very long prices, RTL text.
- One card style per product: white + shadow, or border, or tinted surface. Not mixed.
- Internal padding 16–24px; image edge-to-edge on top (or inset with its own radius = card radius − padding).

### Icons
- **Icons replace or reinforce text; they must be understood in a glance.** If you've never seen an icon used without a label in a successful product, label it.
- **One icon set, one style** (line *or* filled; one stroke width — usually 1.5 or 2px; one corner style). Mixing sets is instantly visible. Recommended sets: Lucide, Phosphor, Heroicons, Tabler, Radix, Material Symbols, SF Symbols on Apple.
- Icons live in a **square bounding box** (16 / 20 / 24 / 32px). Size the box, not the glyph. Optical centering > mathematical centering.
- **Match stroke weight to adjacent text weight** (1.5px stroke next to Regular text; 2px next to SemiBold).
- Tab bar convention: filled icon = active tab, line = inactive. The one acceptable place to mix styles.
- Two jobs: *clarifying* icons (categories, feature lists — decorative, no hit area needed) and *interactive* icons (buttons — need 44px target, tooltip on desktop, `aria-label`).
- Simple always wins. Detail disappears at 16px.

### Navigation
- Three kinds: **visible** (tab bar / top nav — always there), **hidden** (hamburger, sidebar drawer — needs a tap), **contextual** (links, tags, breadcrumbs inside content).
- **≤ 5 destinations → visible nav.** 6–7 → hidden or a dropdown/mega-menu. More than 7 top-level → the IA needs work, not a bigger menu.
- **Mobile tab bar**: full width, **56–84px** tall (+ home-indicator safe area on iOS; push content up toward the top of the bar). Equal-width items, icon above 10–12px label, active in primary color, inactive muted (~50–60% opacity or `text-muted`). Labels all or none — never some. Keep it fixed; it must never scroll away.
- **Desktop top nav**: logo left, links center/left, **CTA last on the right**, utility links (Log in) just before it. Don't interleave buttons between text links. Measure spacing to the button's edge, not its text. Height 56–72px.
- **Sidebar nav (app)**: 240–280px expanded, 64–72px collapsed (icons + tooltips). Don't spread items across the full height — stack from the top with scale spacing; pin account/settings at the bottom. Group with section labels after ~6 items.
- **Mobile drawer**: 75–85% width, dim overlay 50–70% in your darkest gray, closes on outside tap and swipe; items left-aligned to the screen margin.
- **Contextual links must look clickable**: primary color or underline, or a chip; a gray "Read more" that matches body text is invisible.
- Always show **where you are** (active state, breadcrumb, page title) and **how to go back**.

### Imagery
- Choose real assets for a concrete role. Reserve dimensions, use appropriate image formats/sizes, and verify font loading and fallback behavior. Image generation remains optional and follows imagegen-sexyness when useful.
- A "bad photo" is one that doesn't serve the page's purpose, regardless of quality. Travel page ≠ grocery aisle photo.
- **Real over stock**: natural expressions, real settings, no handshake-in-front-of-a-laptop clichés. Mild emotion reads authentic; ecstatic stock-faces read fake.
- **Photos sell emotion, not inventory**: show the outcome (people cooking together), not just the object (a pile of forks) — except on product pages, where the exact product must be shown accurately.
- **Text on photos needs an overlay**: dark gradient (bottom/left), 30–60%, or a brand-tinted overlay; keep the image visible. Check contrast on the lightest region, not the average.
- **One focal point** per image. **Gaze direction leads attention** — a face looking toward the headline/CTA pulls the eye there.
- **Consistency across images**: similar lighting/tone, or a uniform subtle color overlay/grading. Not for product shots that must be color-accurate.
- **Source high-res, serve responsive** (`srcset`, WebP/AVIF, lazy below the fold). **Test every crop ratio** you'll actually use (1:1, 4:5, 4:3, 16:9). Reserve the aspect box to avoid layout shift.
- Mind licenses (Unsplash/Pexels are fine for commercial use; tell clients when something needs a license).
- Never place found photos of real identifiable public figures into a design.

### Illustrations
- Use for: landing-page concepts that photos can't show ("boost creativity"), onboarding, empty states, 404s, achievements/gamification, playful brands.
- Don't use for: real products in a store, luxury/formal personalities (a cartoon on a yacht brokerage kills trust), small sizes where detail dies (use an icon instead).
- One illustration style per product, from one set; they become part of the brand. Keep them large enough to read.
- 3D/isometric and animated illustrations are high-impact and high-cost; one hero, not a dozen.
- **Empty state recipe**: small illustration or icon → one-line headline → one sentence of help → one primary action. Never a blank screen.

### Tables and data
- Left-align text, right-align numbers, tabular figures (`font-variant-numeric: tabular-nums`). Headers in `text-muted`, SemiBold, 12–13px, uppercase with +5% tracking *or* sentence-case 14px — pick one.
- Row height 44–52px; zebra striping *or* row borders, not both; hover highlight; sticky header; sort affordance on hover; bulk-action bar on selection.
- Charts: one accent color + grays; direct labels over legends; no 3D, no gridlines louder than data.

### Overlays: modals, toasts, popovers
- **Modal** for decisions that block progress; max-width 480–560px, 24–32px padding, title → body → actions (primary right). Dim 40–60%. Close on Esc and outside click unless destructive-in-progress.
- **Toast** for non-blocking confirmation, 3–5s, bottom-center/top-right, with an undo when possible.
- **Popover/dropdown** anchored to its trigger, 8px offset, soft shadow, scrollbar when > 6–8 items, keyboard navigable.
- Confirmation dialogs: name the object ("Delete 'Q3 budget.xlsx'?"), buttons say the action ("Delete file" / "Keep file"), never "Yes/No" or "OK/Cancel" where Cancel could mean either thing.

---

## 9. Microcopy

You own the words on buttons, labels, empty states, errors and dialogs. They are UI.
- **Buttons: specific verb + object.** "Next step" > "Next"; "Add to favorites" > "Favorite". Not over-descriptive: "Go to the next step of the process" is noise.
- **No double negatives.** "Cancel subscription?" with a "Cancel" button is a trap. Use "Keep subscription" / "Cancel subscription".
- **Errors say what happened and what to do**: "No internet connection. Check your Wi-Fi and try again." — not "Error 0x3F" or "Something went wrong".
- **Sound human.** Short sentences, contractions ("don't", "you're"), second person, present tense. Dial up formality for banking/legal/enterprise personalities.
- **Front-load the useful word.** "Payment failed — card declined" over "We're sorry, but unfortunately your transaction could not be…".
- **Never lorem ipsum.** Write plausible real content; it changes layout decisions (long titles, real numbers, real names). For long articles, paste real text from the domain as a stand-in.
- Labels: sentence case ("Email address"), no colons, no trailing periods; title case only for proper nouns and nav items if the brand style says so.

---

## 10. Personality

Personality is the thread that connects every asset choice. Decide it first; check consistency last.

| Dial | Playful ↔ Formal |
|---|---|
| Color | saturated, bright, multiple hues ↔ muted, low-saturation, mostly neutral + one accent |
| Type | rounded/geometric sans, heavier weights ↔ serif or neutral grotesk, lighter weights, more whitespace |
| Radius | 16–24px, pills ↔ 0–6px |
| Icons | rounded, filled, chunky ↔ sharp, thin line |
| Imagery | illustrations, bold crops ↔ photography, editorial crops, no illustrations |
| Shadows | colored, glowing ↔ subtle gray or borders only |
| Motion | springy, bouncy ↔ quick, eased, minimal |
| Copy | "Hey! Let's go" ↔ "Welcome. Get started." |

- **Neutral/plain** (clean sans, 8px radius, one blue, gray UI) is the safe middle — fine for tools, forgettable for brands.
- Mixing signals (serif + neon gradient + cartoon mascot) reads as broken, not eclectic. If something "feels off" and you can't say why, it's usually a personality mismatch.
- Design for the audience, not for your own taste or the client's favorite color. A kids' product and a wealth-management product should not share a radius.
- Distinctiveness comes from *committing* to a personality, not from novelty. One memorable choice (a bold type pairing, a signature color, a motion signature) carried consistently beats ten clever ones.

---

## 11. Motion and microinteractions

- Purpose #1: **feedback**. The user did a thing; the UI acknowledges it (toggle slides, heart fills, button presses, item slides out). Purpose #2: **continuity** (where did that panel come from / go?). Purpose #3: delight — only after 1 and 2.
- **Fast.** Micro feedback 100–200ms; component transitions 200–300ms; page/modal transitions 300–400ms; **never over ~500ms** for anything the user is waiting on. Animation that delays the task is a bug, however pretty.
- **Easing**: `ease-out` for things entering/appearing (fast start, settle), `ease-in` for things leaving, `ease-in-out` for things moving between positions, **linear only for continuous** (spinners, progress). Springs for playful personalities; keep them damped.
- Animate **transform and opacity**; avoid animating layout (width/height/top) — jank.
- Hover/press feedback on everything clickable (color shift, lift, scale 0.98 on press). Skeleton screens over spinners for content loads > 300ms; optimistic UI for likes/toggles.
- Respect `prefers-reduced-motion`: swap movement for fades or nothing.
- The showcase-animation trap: 3D hero sequences and long choreographed transitions are hard to implement, slow on real devices, and get uninstalled. Keep it micro.

---

## 12. Accessibility baseline (non-negotiable)

- Contrast: text **≥ 4.5:1** (≥ 3:1 for ≥ 24px or ≥ 19px bold); UI components and icons **≥ 3:1** against adjacent colors. Don't trust your screen — check the numbers (the palette script does this).
- Don't encode meaning in color alone: pair with icon, label, or pattern (error = red *and* an icon *and* text).
- Focus visible on everything interactive (`:focus-visible` ring); logical tab order; Esc closes overlays; arrow keys in menus/tabs.
- Touch targets ≥ 44×44px; spacing ≥ 8px between adjacent targets.
- Real `<button>`/`<a>`/`<label for>`; `aria-label` on icon-only controls; `alt` text that describes purpose; headings in order.
- Text resizes (use rem), layouts reflow at 320px width, nothing depends on hover alone.
- ~4–5% of people are color-blind; many more are on a dim phone in sunlight. Design for them and everyone benefits.

---

## 13. Implementation tokens (starter)

Set these first, derive everything from them. Adjust values to the personality; keep the *structure*.

```css
:root {
  /* type */
  --font-sans: "Inter", ui-sans-serif, system-ui, sans-serif;
  --text-xs: 12px; --text-sm: 14px; --text-base: 16px; --text-lg: 18px;
  --text-xl: 20px; --text-2xl: 24px; --text-3xl: 32px; --text-4xl: 40px; --text-5xl: 56px;
  --leading-tight: 1.15; --leading-snug: 1.3; --leading-normal: 1.55;
  --tracking-tight: -0.02em; --tracking-caps: 0.06em;

  /* spacing (4/8 scale) */
  --sp-1: 4px; --sp-2: 8px; --sp-3: 12px; --sp-4: 16px; --sp-5: 20px; --sp-6: 24px;
  --sp-8: 32px; --sp-10: 40px; --sp-12: 48px; --sp-16: 64px; --sp-20: 80px; --sp-24: 96px;

  /* radius */
  --radius-sm: 6px; --radius-md: 10px; --radius-lg: 16px; --radius-full: 999px;

  /* color roles (light) — fill from your palette */
  --bg: #fcfcfd; --bg-subtle: #f4f5f7; --surface: #ffffff;
  --border: #e4e7ec; --border-strong: #cfd4dc;
  --text: #14191f; --text-muted: #5b6573; --text-disabled: #9aa3ae;
  --primary: #0c64d4; --primary-hover: #0a52ae; --primary-active: #084087;   /* filled buttons: white text passes 4.5:1 */
  --primary-ui: #3e8ef4; --brand: #3e8ef4;                                   /* links, icons, rings, logo: >= 3:1 on white */
  --primary-subtle: #f1f7fd; --primary-subtle-text: #084087; --on-primary: #ffffff;
  --success: #1b743c; --success-ui: #27a555; --success-subtle: #f3fbf6; --success-text: #1b743c; --on-success: #ffffff;
  --warning: #f6a71d; --warning-ui: #b17307; --warning-subtle: #fdf9f1; --warning-text: #895905; --on-warning: #14191f;
  --danger:  #db2a24; --danger-ui:  #db2a24; --danger-subtle:  #fcf3f3; --danger-text:  #7b1814; --on-danger:  #ffffff;
  --info:    #0e7381; --info-ui:    #1294a6; --info-subtle:    #f2fbfd; --info-text:    #0e7381; --on-info:    #ffffff;

  /* elevation (tinted, soft) */
  --shadow-1: 0 1px 2px rgba(20,25,31,.06);
  --shadow-2: 0 1px 2px rgba(20,25,31,.05), 0 4px 12px rgba(20,25,31,.08);
  --shadow-3: 0 2px 4px rgba(20,25,31,.05), 0 12px 32px rgba(20,25,31,.12);
  --shadow-primary: 0 8px 24px rgba(62,142,244,.30);

  /* motion */
  --ease-out: cubic-bezier(.16,1,.3,1); --ease-in: cubic-bezier(.7,0,.84,0);
  --ease-in-out: cubic-bezier(.65,0,.35,1);
  --dur-fast: 150ms; --dur-base: 240ms; --dur-slow: 360ms;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
  --bg: #0f1115; --bg-subtle: #161a20; --surface: #1b2028;
  --border: #2a313b; --border-strong: #3a4350;
  --text: #e8eaee; --text-muted: #9aa3b2; --text-disabled: #5e6775;
  --primary: #5ea1f7; --primary-hover: #74b0f9; --primary-active: #4a90ee; --primary-ui: #8bbbf8;
  --primary-subtle: #172a44; --primary-subtle-text: #c0d8f6; --on-primary: #0b1526;
  --success: #6adc94; --success-ui: #9ce8b8; --success-subtle: #0f2f1a; --success-text: #9ce8b8; --on-success: #0b1526;
  --warning: #f8ba4e; --warning-ui: #fad189; --warning-subtle: #372507; --warning-text: #fad189; --on-warning: #14191f;
  --danger:  #e56661; --danger-ui:  #ee9996; --danger-subtle:  #310d0c; --danger-text:  #ee9996; --on-danger:  #14191f;
  --info:    #59dced; --info-ui:    #91e7f3; --info-subtle:    #0a2f33; --info-text:    #91e7f3; --on-info:    #0b1526;
  --shadow-1: none; --shadow-2: 0 0 0 1px rgba(255,255,255,.04); --shadow-3: 0 16px 48px rgba(0,0,0,.5);
}}
@media (prefers-reduced-motion: reduce) { :root { --dur-fast: 0ms; --dur-base: 0ms; --dur-slow: 0ms; } }
```

Tailwind users: put the same values in `theme.extend` and use semantic names (`bg-surface`, `text-muted`), not raw grays, in components. Component recipes (button, input, card, tab bar, modal) are in `references/css-recipes.md` if present.

---

## 14. Review checklist — run before shipping

**Hierarchy**
- [ ] Blur test: page purpose, primary action, and grouping are visible at a squint
- [ ] Exactly one primary action per view; attention-grabbers ≤ 2
- [ ] Most important content is top/left; actions bottom/right

**Layout & space**
- [ ] Everything sits on the grid; all gaps from the spacing scale; no one-off values
- [ ] Space between groups > space within groups
- [ ] Nothing (except full-bleed media/nav) touches screen edges; mobile margins 20–24px
- [ ] Reading content ≤ 65–75ch; forms not stretched

**Type**
- [ ] One typeface (two max, contrasting); ≤ 8 sizes from a named scale
- [ ] Body 16px / 1.5–1.6; headings 1.1–1.3; no light weights under 24px
- [ ] Left-aligned body; centered only for short text; no ugly rags/orphans
- [ ] Heading/body weight pair skips a weight

**Color & depth**
- [ ] Grays dominate; primary used only for interaction/emphasis; no pure black/white harshness
- [ ] Semantic colors unambiguous vs. brand color
- [ ] All text ≥ 4.5:1; components ≥ 3:1; checked numerically, both themes
- [ ] Shadows soft, tinted, only on raised/interactive surfaces; ≤ 4 elevation levels
- [ ] Gradients (if any) same-hue-family, few, subtle

**Components**
- [ ] Every interactive element has hover, focus-visible, active, disabled (and loading/empty/error where relevant)
- [ ] Buttons: consistent radius/height; labels are specific verbs; destructive clearly marked
- [ ] Forms: visible labels, single column, optional marked, inline validation, width-matched fields
- [ ] Cards tested with long text, missing images, 0/1/many items
- [ ] One icon set, one stroke, one style; unknown icons labeled; 44px targets
- [ ] Nav shows current location; ≤ 5 visible destinations; CTA last on desktop

**Content & personality**
- [ ] Real content, no lorem ipsum; errors explain the fix; no double-negative dialogs
- [ ] Color, type, radius, icons, imagery, motion, and copy all agree with the stated personality
- [ ] Imagery fits purpose, has overlay where text sits, consistent tone, licensed

**Motion & a11y**
- [ ] Feedback on every interaction; durations ≤ 300ms typical, nothing > 500ms blocking
- [ ] Reduced-motion respected; keyboard-operable; semantic elements; alt text
- [ ] Layout holds at 320px and 1920px; no layout shift from images/fonts

**Final**
- [ ] You can state the reason for every non-default choice in one sentence
- [ ] The amateur tells are gone: default drop shadows, pure black, mixed icon sets, placeholder-only labels, three accent colors, centered paragraphs, inconsistent radii, buttons that say "Submit"

---

## 15. The amateur tells (quick scan)

Pure `#000` text or shadows · harsh `0 4px 4px rgba(0,0,0,.25)` shadows · five different grays that aren't a ramp · two or three competing accent colors · rainbow gradients · centered body paragraphs · Light-weight small text · mixed icon packs or stroke widths · radius 4px here, 12px there · placeholder-only form labels · asterisks on every field · "Submit"/"OK"/"Yes" buttons · lorem ipsum · stock handshake photos · text touching edges · every element shouting · no hover/focus states · spinners for everything · 800ms transitions · a hamburger menu hiding three links · dark mode that is just inverted colors · nothing left-aligned to anything.
