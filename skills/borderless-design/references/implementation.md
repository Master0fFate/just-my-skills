# Implementation

## Inspect before integrating

Read the consumer's manifest and lockfile before any framework-specific work. Check its global CSS, theme provider, component library, callers, browser support, and existing layer scale. This skill has no application manifest and requires no dependency installation.

Prefer plain CSS and native controls. Reuse established application components rather than introducing a competing button library, dialog manager, validation library, or theme provider.

## CSS adoption

Load `assets/borderless.css` once, then apply `.bl-root` to the application's styled region. The tokens are namespaced `--bl-*`; primitives are scoped to `.bl-root`. The stylesheet's root theme declaration is appropriate for the standalone specimen, not an instruction to override an existing provider.

In an existing app, move or map the root theme integration into the existing authority. Scope the tokens to the intended region if the system is used only in one feature. Do not copy literal colors into component CSS or framework configuration.

```html
<link rel="stylesheet" href="./borderless.css">
<div class="bl-root">
  <main class="bl-page bl-stack">
    <section class="bl-card bl-stack" aria-labelledby="task-title">
      <h1 id="task-title">Profile</h1>
      <p>A floating panel with crisp foreground content.</p>
    </section>
  </main>
</div>
```

This fragment shows structure. Keep scene artwork behind panels and use `.bl-card--inset` for darker compact groups. `.bl-button--quiet` supplies floating microcontrol tint without another backdrop filter; `.bl-icon` adds selective icon glow. Do not apply blur to every descendant.

## Theme mechanism and precedence

The standalone CSS uses `color-scheme: light dark` and `light-dark()` semantic values. With no root `data-theme` attribute, the browser follows the system preference. `data-theme="light"` or `data-theme="dark"` restricts `color-scheme` to that explicit choice, overriding the system preference.

Only these two explicit values are supported. “System” removes the attribute; do not write `data-theme="system"`. The preview starts with explicit dark mode to match the reference. Selecting System removes that attribute. It has no persistence because it has no stored preference to restore.

`color-scheme` also informs native controls. The component tokens then select the matching values; they do not require duplicated component styles or `dark:*` classes. This implementation targets current browsers supporting `light-dark()`; inspect the consumer's browser matrix before adoption. For older browsers, generate equivalent light/dark token declarations from the canonical palette during integration, rather than maintaining a second independent palette.

If the application already has a provider, keep it authoritative. Map `--bl-*` to its semantic variables or let the provider set the existing root attribute and scheme. Do not operate `.dark` and `data-theme` as independent authorities. If the provider uses `.dark`, adapt this root wiring once instead of adding another switch.

For persisted preferences, reuse the provider's existing first-paint initialization. In SSR, use the same server-visible preference for the initial attribute and hydrated provider state; if the preference is unknown, allow system mode rather than rendering a conflicting explicit theme. Do not add a late effect that visibly repaints the page or creates a hydration mismatch.

## Material enhancement and accessibility

The stylesheet starts with `--bl-card-solid`, `--bl-inset-solid`, and `--bl-raised-solid` as the active surfaces and `--bl-backdrop: none`. An `@supports` check for standard or WebKit backdrop filtering switches the semantic roles to alpha tints and activates the shared `--bl-panel-blur`. Both `backdrop-filter` and `-webkit-backdrop-filter` are supplied. Start near 16–24px and tune only after seeing the scene; larger blur is not automatically better glass.

Partial transparency is required to see backdrop filtering. Ancestor `opacity` and `filter` can create backdrop roots and change what is sampled; do not put them on the content wrapper. Keep independent panels as siblings rather than repeatedly blurring nested cards. Do not use viewport-sized backdrop filters, animated filters/shadows/particles, permanent `will-change`, polling, or a canvas backdrop. The specimen's scene is static CSS plus a local SVG.

Use a native Surface select with System, Glass, and Solid. System removes root `data-transparency` and is the consumer default; `prefers-reduced-transparency: reduce` then selects solid surfaces without blur/glow. Solid sets `data-transparency="reduce"` and always requests that fallback. Glass sets `data-transparency="glass"`: an informed opt-in overriding only OS reduced transparency, without changing system settings. The labeled Glass preview explicitly starts with Glass selected, just as it starts Dark; this is a demonstration choice, not the application's default.

The supported-filter enhancement stays inside `@supports`. The OS reduced-transparency rule excludes only `:root[data-transparency="glass"]`; Glass therefore cannot enable unsupported filters. Later `prefers-contrast: more` rules still select solid surfaces with no blur/glow, and `forced-colors` still uses system colors, edges, and native controls without `forced-color-adjust: none`. Do not introduce a more-specific Glass override that defeats these rules. Reduced motion remains separate; disabling movement alone does not reduce transparency.

Explain this precedence in visible help associated with the select. Near Appearance, outside the hero, show “System reduces transparency” and the Glass opt-in route when applicable. Use `matchMedia` change listeners for reduced transparency, increased contrast, and forced colors, plus `CSS.supports` for filter availability, so the derived status explains the effective fallback rather than promising glass where it is unavailable. No polling or system-setting changes.

See [MDN backdrop-filter](https://developer.mozilla.org/en-US/docs/Web/CSS/backdrop-filter) and [reduced transparency](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-transparency). Match these fallbacks when adapting the primitives into a framework.

## Tailwind v4

Inspect the installed version first. Keep the actual palette in CSS; map aliases using [`@theme inline`](https://tailwindcss.com/docs/theme) so generated utilities refer to the semantic variables.

```css
@import "tailwindcss";
@import "./borderless.css";

@theme inline {
  --color-bl-canvas: var(--bl-canvas);
  --color-bl-card: var(--bl-card);
  --color-bl-text: var(--bl-text);
  --color-bl-action: var(--bl-action);
  --color-bl-action-text: var(--bl-action-text);
  --radius-bl-card: var(--bl-radius-card);
  --shadow-bl-card: var(--bl-shadow-card);
}
```

Use `.bl-card` for the complete material, or combine utilities such as `bg-bl-card text-bl-text rounded-bl-card shadow-bl-card` with both backdrop-filter declarations using `var(--bl-backdrop)`. Background color alone does not apply blur. Token-driven colors already switch themes, so adding `dark:bg-*` is unnecessary.

Only if a non-token style needs an explicit dark variant, align it with the same attribute authority:

```css
@custom-variant dark (&:where([data-theme="dark"], [data-theme="dark"] *));
```

That variant covers explicit dark mode only. It does not match absent-attribute system-dark mode; keep system-adaptive colors in the semantic tokens, or have the existing provider expose a resolved theme before using such a variant. Do not silently add a class-based dark variant alongside it. See [Tailwind dark mode](https://tailwindcss.com/docs/dark-mode).

## Tailwind v3

For an installed v3 consumer, map names under `theme.extend` in `tailwind.config.js`. Do not paste v4 directives into its configuration or overwrite the built-in `slate` namespace.

```js
module.exports = {
  theme: {
    extend: {
      colors: {
        bl: {
          canvas: 'var(--bl-canvas)',
          card: 'var(--bl-card)',
          text: 'var(--bl-text)',
          action: 'var(--bl-action)',
          'action-text': 'var(--bl-action-text)',
        },
      },
      borderRadius: { 'bl-card': 'var(--bl-radius-card)' },
      boxShadow: { 'bl-card': 'var(--bl-shadow-card)' },
    },
  },
};
```

No `darkMode` configuration is needed for these semantic color aliases. Do not add opacity modifiers to material utilities; the canonical tint already owns alpha, and solid fallback modes must remain solid. Scope utilities and preflight according to the consumer's existing setup; this example is not a complete app configuration.

## Migrate legacy tokens

Replace usages directly when practical. If callers require a staged migration, define temporary aliases only inside the migrated feature's wrapper; record their removal in the consumer's normal tracking mechanism.

| Old token | Replacement |
| --- | --- |
| `--canvas-bg` | `--bl-canvas` |
| `--card-surface` | `--bl-card` |
| `--card-surface-blur` | `--bl-card` tint/fallback plus `--bl-backdrop` on the panel root |
| `--text-primary` | `--bl-text` |
| `--text-secondary` | `--bl-text-secondary` |
| `--text-muted` | `--bl-text-muted` |
| `--pill-bg`, `--pill-surface` | `--bl-control`, not input fill |
| `--pill-bg-hover`, `--pill-surface-hover` | `--bl-control-hover` |
| `--track-bg`, `--track-fill` | Prefer native range; audit any retained custom track |
| `--shadow-ambient` | `--bl-shadow-card` |
| `--shadow-media` | Usually remove; otherwise audit elevation role |

```css
.migrating-feature {
  --canvas-bg: var(--bl-canvas);
  --card-surface: var(--bl-card);
  --text-primary: var(--bl-text);
}
```

Aliases are one-way compatibility bindings, not another palette. Audit old hardcoded hover, pressed, disabled, and dark values before removing the legacy theme block.

## Verification and boundaries

Open `assets/preview.html` directly from disk. The three-panel Glass preview starts with explicit Dark and Glass. Choose System, Light, and Dark under Theme; change the OS/browser preference while System is selected and confirm explicit theme choices win. Under Surface, choose System and verify absent `data-transparency`, OS reduced-transparency fallback, and the actionable Appearance status. Choose Glass while OS reduced transparency is active: supported panels must regain alpha tints and blur. Choose Solid: panels must stay opaque without blur/glow regardless of OS changes. Verify event-driven status updates. Increased contrast, forced colors, and unsupported-backdrop fallback must remain effective even with Glass selected.

Open Edit profile, submit missing, too-short, and valid display names, and check the local-only result and updated hero. Close dialogs with their button and Escape; confirm focus returns to the opener. Choose a local audio file, play/pause, seek, change volume, reach the end, and replace the file. Try unsupported media and confirm errors are visible across the full media row with recovery text and unavailable controls disabled. Routine live audio feedback stays visually hidden; Choose audio sits beside Appearance in the footer. At 692px, preserve the 500×428px hero, 500×91px account row, and 32px gaps; the media row should be about 110–140px tall with cover, title/seek/time, and horizontal playback/volume groups. At 400px and below, actions may wrap to a second row; ranges retain 44px targets and bounded, shrinkable widths. No selection should autoplay; no progress should be simulated.

Use keyboard-only navigation, 320px viewport width, long translated labels, RTL, 200% text enlargement, and 400% zoom. Inspect focus clipping, full-page overflow, live feedback, and the accessible names of native controls. Test reduced motion independently of transparency, and forced colors; shadows must not be the only source of structure or necessary control identity.

Measure actual composited foreground/background pairs across the brightest and darkest scene regions, especially fields, native control states, themes, fallback modes, and consumer overrides. Blur and glow are not evidence of legibility. The specimen does not demonstrate a server, durable storage, server-backed async operations, every table/navigation pattern, or universal browser compatibility. Do not describe it as production-ready or WCAG-compliant without a contextual audit.
