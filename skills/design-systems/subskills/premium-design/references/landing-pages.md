# Graphite landing pages

Leave the hero unboxed. Where a dialog or card is needed, give it the same quiet diagonal fade as the [native card](card-reference.svg); do not frame the whole page.

## Compose the screen

- Give the first screen one job. Use one wordmark, one plain headline, one supporting line, and one primary action. Keep navigation and factual footer copy secondary; omit either if it has no job. If there is nothing to download, explain the product instead of showing a dead Downloads button.
- Align the header, hero, and footer to the same edges. On desktop, balance left-aligned copy against one open product visual; give the copy enough width to wrap naturally. On phones, stack text and action before the visual. Keep the space the content earns. Do not fill it with badges, feature tiles, dividers, nested cards, or a second call to action.
- If the brief calls for a one-screen site, give the document a viewport **minimum** height and let the hero take the remaining space. Tighten the gaps on short screens, not the type or hit targets. Fit the normal sizes without scrolling; allow natural scrolling at high zoom or unusually short heights instead of clipping content or locking page overflow.
- Use one readable type family and three text tones. Set the headline through size and weight, not gradient text. Use a high-contrast, 48 px pill for the primary action when it suits the brand; keep other controls plain, keyboard-visible, and at least 44 px where practical. Keep claims tied to features that actually work.

## Place the material

Use one broad neutral falloff behind the composition. In the Sliploom reference, the field runs from `#242424` at the illuminated center through `#1B1B1B` to `#101010` at the outer edge. Use `#FAFAFA` for primary ink, `#D4D4D4` for body copy, and `#BDBDBD` for quiet text. The white action steps to `#E8E8E8` on hover and `#D9D9D9` on press, with dark text throughout. These are starting values, not reasons to recolor an established brand.

Leave the hero and its illustration borderless. Use one real product view or an illustration of what the product does, not a fake dashboard or decorative glow. If short supporting material needs a dialog, use a named native `<dialog>` with a visible Close button, Escape, and focus returned to the opener. Apply the dark card surface to the panel, not the scrim:

```css
.graphite-card {
  color: #fafafa;
  background: linear-gradient(135deg, #101010 30%, #000 80%) border-box;
  border: 1px solid #ffffff12;
  border-radius: 24px;
  box-shadow: none;
}
```

Paint the fill under the translucent border so the outline fades with the card. Blur only the scrim if supported; use scrim dimming without blur otherwise. For reduced transparency or increased contrast, use a solid `#101010` field and `#242424` panel with a `#777777` border; respect system colors in forced-colors mode.

## Make motion explain something

- Keep the headline, wordmark, and layout still. A product demonstration should show a beginning, change, and result. In the Sliploom illustration the sender stages a file, packets follow the actual route, and the receiver reconstructs the file before confirming. A sliding icon alone does not explain that handoff.
- Let a demonstration settle by default. When the brief calls for a continuous loop, match the final and first poses so the reset is invisible. If motion starts automatically and runs for more than five seconds alongside reading content, provide a way to pause, stop, or hide it. If controls would clutter the layout, make playback intentional rather than autoplaying indefinitely. Reduced motion uses a meaningful still, not an empty visual.
- Keep any dialog entrance on the scrim. An opacity fade around 200 ms can soften the cut. Give the dialog content and focus immediately, and keep Escape immediate even mid-fade. Prefer CSS, system fonts, and local assets when they do the job; no animation library is needed just to fade a backdrop.

## Review in a browser

Check a wide desktop, a short laptop viewport, and a narrow phone (320 px where supported). Check the keyboard focus path, dialog dismissal and re-entry, touch targets, and reflow at larger text sizes. Verify contrast against the composited surface and view the still and solid fallbacks. For animated art, watch the handoff at both ends and cross the loop boundary if present. Report the sizes, browsers, and states actually exercised.
