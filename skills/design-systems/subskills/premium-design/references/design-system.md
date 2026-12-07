# Sliploom graphite glass

Build around one task: a graphite field, one work pane with a subtle rim, and one high-contrast action.
In Sliploom, that task is a file transfer. History, transport switching, and status stay legible but quieter. Leave the rest of the field open;
use neither accent colors nor extra cards to fill it. Preserve existing workflows and platform preferences.

[Machine-readable tokens](tokens.json) · [Default dark card](card-reference.svg) · [Desktop snapshot (layout only)](seam-desktop.png)

Color tokens use `#RRGGBB` or `#RRGGBBAA` (alpha last); gradient stops run from 0 to 1.
Device dimensions are reference values, not mandatory breakpoints for other apps. For the same lighting on an unboxed web hero, see [Graphite landing pages](landing-pages.md).

## Material stack · back to front

1. **Optional Windows acrylic.** Use the native transient window backdrop (build 22621+),
   or native accent acrylic where supported (build 17763+, graphite `#202020` at `160/255` alpha).
   Only count acrylic as present after it is applied. The layers below are drawn gradients, not blur;
   do not promise blur on Android, on other desktop platforms, or when native acrylic is unavailable.
2. **Backdrop.** Desktop: radial `#2B2B2B` → `#101010`, center `(0.50, 0.46)`, radius `1.0`
   in renderer units; both stops at `144/255` alpha with native acrylic, opaque without it.
   Android: centered radial at `0.53 ×` the largest dimension; dark `#353535` → `#101010`,
   light `#E1E1E1` → `#FAFAFA`.
3. **Default dark card (desktop and Android).** Use `dark.card` on both platforms. Its opaque linear
   gradient runs at 135° (CSS convention, toward the lower right): hold `#101010` from 0–30%,
   blend to `#000000` from 30–80%, then hold black through 100%. Use a 24-unit corner radius
   and draw a 1-unit inset stroke of white at 7% alpha (`#FFFFFF12`) over the fill. Units are
   logical px on desktop and dp on Android. No card shadow, elevation, or acrylic. This recipe
   was tuned by eye to approximate the reference image, not measured from it.
4. **Android light card.** Keep the 24 dp radius, `#FFFFFFD9` fill and 12 dp shadow elevation.
   The 1 dp rim runs vertically from `#FFFFFF` at 0% through `#E2E2E2` at 42% to `#D0D0D0` at 100%.
   The solid and high-contrast alternatives are listed under Accessibility below.

## Composition and type

- **Desktop** (logical units): dark appearance; window 860 × 400, minimum 824 × 400.
  Under the title bar, center a frame up to 960 wide with 16 padding. Top-align the growing work pane
  (480 flex basis) and unboxed history (272 flex basis, 20 top inset), with 20 between columns.
  Pane padding/gap are 17/16; the task stack uses 12, action groups 8, and paired mode switches 4.
  Keep one task title in the pane, with mode switches beside it. Use the source minimum rather than
  shrinking the whole desktop layout to phone scale.
- **Phone** (dp): center one pane at rest within the safe drawing area. Cap the pane at 480 dp
  and use 24 dp inner padding and spacing. Scroll when space is constrained instead of shrinking
  type or touch targets.
- **Desktop type:** bundled Roboto; task heading 24/500 and `#FAFAFA`, wrapping as needed.
  Metadata is 14 and `#BDBDBD`. Wordmark: 14/600 with 2 tracking, 8 gap to the 36 × 16 seam mark.
- **Android type:** system sans; heading 28 sp medium/34, body 16/24, detail 14/20,
  control label 16/22 medium (size/line height in sp).

## Controls and states

- **Desktop primary:** 44 high, 10 radius, 16 horizontal padding, 16/500 label.
  White with `#101010` text; hover `#E8E8E8`, pressed `#D9D9D9`, disabled `#272727` with `#BDBDBD`.
  The base action is full width; the transfer action variant is 144 wide.
- **Desktop quiet:** transparent with `#BDBDBD` text; 36 high, 12 horizontal padding, 14 label.
  Hover `#272727`, pressed `#353535`; buttons share a 2-unit `#FAFAFA` focus outline offset by 3.
- **Desktop code field:** 36 high, 8 radius; black fill at `48/255` alpha, `#767676` border at
  `192/255`, opaque `#B0B0B0` on focus. Keep the accessible name and secure entry behavior.
- **Android controls:** 12 dp radius, at least 48 dp target. Primary fill is white in dark theme,
  black in light theme; make the opposite-contrast label readable.
- Preserve readiness and cancellation rules. During a transfer, replace the primary with **Cancel**
  where supported; disable conflicting actions while busy. Use clear status text and polite live
  announcements, not color alone. Keep the manual code alternative when offering a QR code.

## Fluid motion

The Sliploom reference is the Android Send/Receive swipe. Use native paging or another interruptible
scroll primitive. Do not add a separate timeline for the indicator.

- **Move the whole object.** Move the fill, rim, and controls together; move any variant-specific
  shadow with them. Keep the wordmark and backdrop still. Keep the card’s corners clear during the swipe. Match
  the two idle card heights and primary button positions using measured text, not fixed text boxes.
- **Use one live position.** In Compose, `position = currentPage + currentPageOffsetFraction`.
  For dot `i`, the filled opacity is `clamp(1 - abs(position - i), 0, 1)` and the ring opacity
  is its inverse. The dots stay in place and crossfade as the card moves, before release. Read
  progress in the draw phase; do not reflow the layout or apply extra easing during the drag.
- **Separate feedback from commitment.** Let the platform handle release and settling. A reversal
  starts from the current position; a short swipe returns the card and dots together. Keep focus,
  accessible selection, and actionable controls on the committed page once the swipe settles.
- **Keep motion optional and useful.** Use the platform’s reduced-motion controls. Remove
  decorative travel, bounce, and secondary effects; for programmatic changes, prefer a simple
  fade or an instant switch. Keep navigation and state clear without gestures or animation.

## Accessibility and visual verification

- Desktop increased contrast or reduced transparency: disable acrylic; use opaque `#101010`
  backdrop, `#242424` pane and `#777777` rim, without the pane shadow.
- Android opaque contrast variants: dark `#202020` pane with `#808080` rim;
  light `#FFFFFF` pane with `#777777` rim. Preserve system theme and accessibility preferences.
- Compare the desktop at its default and minimum size with and without acrylic, then in opaque mode.
  Use the desktop snapshot for column alignment and spacing only. Compare the default dark pane
  with the card reference: the faint rim should stay continuous and the fill should not change
  when window acrylic toggles. Check the radial backdrop, quiet history, and single dominant action.
- Inspect Android dark/light and opaque variants at narrow width and large text. Verify scroll reach,
  readable labels, uncut focus indicators, text contrast on the actual composite, and distinguishable
  disabled, busy, and error states without relying on color. Remove personal paths from shared captures.

Source credit: `apps/desktop/src/{material,dashboard,send_ui,main,acrylic}.rs`;
`apps/android/app/src/main/java/org/projectseam/android/{SliploomMaterial,MainActivity}.kt`.
