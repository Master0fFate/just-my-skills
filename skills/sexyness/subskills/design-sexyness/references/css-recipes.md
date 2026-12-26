# Component recipes

Starting points governed by [SKILL.md](../SKILL.md) and its anti-template policy. The [visual craft token starter](visual-craft.md#implementation-tokens) uses short color names such as `--bg` and `--primary`, while these recipes use `--color-bg` and `--color-primary`; map the color names consistently before use. Adapt radius, weight, motion, and structure to the task, while preserving accessibility.

Contents: [base](#base) · [button](#button) · [input](#input-and-textarea) · [select](#select) · [scroll threshold](#scroll-threshold) · [checkbox/radio/switch](#checkbox-radio-switch) · [card](#card) · [tab bar](#mobile-tab-bar) · [top nav](#desktop-top-nav) · [sidebar](#app-sidebar) · [modal](#modal) · [toast](#toast) · [table](#data-table) · [skeleton](#skeleton-loading) · [empty state](#empty-state) · [utilities](#utilities) · [tailwind mapping](#tailwind-mapping)

---

## Base

```css
*, *::before, *::after { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
body {
  margin: 0; background: var(--color-bg); color: var(--color-text);
  font: 400 var(--text-base)/var(--leading-normal) var(--font-sans);
  -webkit-font-smoothing: antialiased; text-rendering: optimizeLegibility;
}
h1, h2, h3 { margin: 0; line-height: var(--leading-tight); letter-spacing: var(--tracking-tight); text-wrap: balance; }
h1 { font-size: var(--text-4xl); font-weight: 700; }
h2 { font-size: var(--text-3xl); font-weight: 700; }
h3 { font-size: var(--text-xl);  font-weight: 600; line-height: var(--leading-snug); letter-spacing: 0; }
p  { margin: 0; max-width: 65ch; text-wrap: pretty; }
.muted { color: var(--color-text-muted); }
.eyebrow { font-size: var(--text-xs); font-weight: 600; letter-spacing: var(--tracking-caps); text-transform: uppercase; color: var(--color-text-muted); }
img, svg, video { display: block; max-width: 100%; height: auto; }
:focus-visible { outline: 2px solid var(--color-primary-ui); outline-offset: 2px; border-radius: 4px; }
.container { width: min(100% - 2*var(--sp-5), 1200px); margin-inline: auto; }
@media (min-width: 768px) { .container { width: min(100% - 2*var(--sp-12), 1200px); } }
```

## Button

```css
.btn {
  --h: 44px;
  display: inline-flex; align-items: center; justify-content: center; gap: var(--sp-2);
  height: var(--h); padding-inline: var(--sp-6);
  font: 600 var(--text-sm)/1 var(--font-sans);
  border-radius: var(--radius-md); border: 1px solid transparent;
  cursor: pointer; user-select: none; white-space: nowrap;
  transition: background var(--dur-fast) var(--ease-out), box-shadow var(--dur-fast) var(--ease-out),
              transform var(--dur-fast) var(--ease-out), color var(--dur-fast) var(--ease-out);
}
@media (prefers-reduced-motion: no-preference) {
  .btn:active { transform: scale(0.97); }
}
.btn:disabled, .btn[aria-disabled="true"] { opacity: .45; cursor: not-allowed; box-shadow: none; transform: none; }
.btn .icon { width: 18px; height: 18px; }
.btn--sm { --h: 36px; padding-inline: var(--sp-4); font-size: 13px; position: relative; }
.btn--sm::before { content: ""; position: absolute; inset: -4px 0; }
.btn--lg { --h: 52px; padding-inline: var(--sp-8); font-size: var(--text-base); }
.btn--full { width: 100%; }

.btn--primary { background: var(--color-primary); color: var(--color-on-primary); box-shadow: var(--shadow-1); }
.btn--primary:active { background: var(--color-primary-active); box-shadow: none; }
.btn--primary.btn--glow { box-shadow: var(--shadow-primary); }

.btn--secondary { background: var(--color-surface); color: var(--color-text); border-color: var(--color-border-strong); }
.btn--soft { background: var(--color-primary-subtle); color: var(--color-primary-subtle-text); }

.btn--ghost { background: transparent; color: var(--color-text-muted); }
.btn--link { background: none; padding: 0; height: auto; color: var(--color-primary); text-decoration: underline; text-underline-offset: 3px; }

.btn--danger { background: var(--color-surface); color: var(--color-danger-text); border-color: var(--color-danger-ui); }
.btn--danger.btn--confirm { background: var(--color-danger); color: var(--color-on-danger); border-color: transparent; }

@media (hover: hover) and (pointer: fine) {
  .btn--primary:hover { background: var(--color-primary-hover); box-shadow: var(--shadow-2); }
  .btn--secondary:hover { background: var(--color-bg-subtle); border-color: var(--color-text-disabled); }
  .btn--soft:hover { filter: brightness(.97); }
  .btn--ghost:hover { background: var(--color-bg-subtle); color: var(--color-text); }
  .btn--danger:hover { background: var(--color-danger-subtle); }
}

.btn--icon { width: var(--h); padding: 0; position: relative; }
.btn--icon::before { content: ""; position: absolute; inset: -4px; }

.btn[data-loading="true"] { pointer-events: none; position: relative; }
.btn[data-loading="true"] > * { visibility: hidden; }
.btn[data-loading="true"]::after {
  content: ""; position: absolute; width: 16px; height: 16px; border-radius: 50%;
  border: 2px solid currentColor; border-right-color: transparent;
  animation: spin .7s linear infinite;
}
@keyframes spin { to { transform: rotate(360deg); } }
@media (prefers-reduced-motion: reduce) {
  .btn[data-loading="true"]::after { animation: none; border-right-color: currentColor; border-style: dotted; }
}
```

Wrap loading-button text in a `<span>` so `.btn[data-loading="true"] > *` hides it while preserving button width and `currentColor` for the spinner. Pairs: `<div class="actions"><button class="btn btn--secondary">Back</button><button class="btn btn--primary">Next step</button></div>` with `.actions { display:flex; gap: var(--sp-3); justify-content:flex-end; }`.

## Input and textarea

```css
.field { display: grid; gap: var(--sp-2); }
.field__label { font-size: var(--text-sm); font-weight: 500; color: var(--color-text); }
.field__label .optional { color: var(--color-text-muted); font-weight: 400; }
.field__hint, .field__error { font-size: 13px; color: var(--color-text-muted); }
.field__error { color: var(--color-danger-text); display: flex; gap: 6px; align-items: center; }

.input {
  width: 100%; height: 44px; padding: 0 var(--sp-4);
  font: 400 var(--text-base)/1 var(--font-sans); color: var(--color-text);
  background: var(--color-surface); border: 1px solid var(--color-border-strong); border-radius: var(--radius-md);
  transition: border-color var(--dur-fast), box-shadow var(--dur-fast);
}
.input::placeholder { color: var(--color-text-disabled); }
@media (hover: hover) and (pointer: fine) {
  .input:hover { border-color: var(--color-text-disabled); }
}
.input:focus { outline: 2px solid transparent; outline-offset: 2px; border-color: var(--color-primary-ui); box-shadow: 0 0 0 3px color-mix(in srgb, var(--color-primary-ui) 20%, transparent); }
.input[aria-invalid="true"] { border-color: var(--color-danger-ui); }
.input[aria-invalid="true"]:focus { box-shadow: 0 0 0 3px color-mix(in srgb, var(--color-danger-ui) 20%, transparent); }
.input[data-valid="true"] { border-color: var(--color-success-ui); }
.input:disabled { background: var(--color-bg-subtle); color: var(--color-text-disabled); cursor: not-allowed; }
.input:read-only { background: var(--color-bg-subtle); }
textarea.input { height: auto; min-height: 120px; padding-block: var(--sp-3); line-height: var(--leading-normal); resize: vertical; }

/* with leading icon */
.input-wrap { position: relative; }
.input-wrap .icon { position: absolute; left: 14px; top: 50%; translate: 0 -50%; width: 18px; height: 18px; color: var(--color-text-muted); pointer-events: none; }
.input-wrap .input { padding-left: 42px; }

/* short fields on a row */
.field-row { display: grid; grid-template-columns: 1fr 1fr; gap: var(--sp-4); }
.field--short .input { max-width: 140px; }
```

Markup: label always present (`<label class="field__label" for="email">Email address <span class="optional">(optional)</span></label>`), hint/error linked via `aria-describedby`. Group sections with `gap: var(--sp-8)` between `<fieldset>`s and `gap: var(--sp-5)` between fields.

## Select

```css
.select {
  appearance: none; padding-right: 40px;
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='16' height='16' fill='none' stroke='%23546478' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M4 6l4 4 4-4'/></svg>");
  background-repeat: no-repeat; background-position: right 14px center;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) .select {
    background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='16' height='16' fill='none' stroke='%239facbc' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M4 6l4 4 4-4'/></svg>");
  }
}
:root[data-theme="dark"] .select {
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='16' height='16' fill='none' stroke='%239facbc' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M4 6l4 4 4-4'/></svg>");
}
```
Use a native `<select>` for ≤ 15 options (or wrap with an inline `<svg>` chevron using `currentColor` if forced-colors tracking is required). Beyond that, a combobox with type-to-filter, keyboard navigation, and max-height ~320px. For a custom list, use the actual overflow and the threshold below instead of forcing a scrollbar by item count.

## Scroll threshold

For a bounded vertical region, suppress scrolling below 3 CSS pixels of overflow and enable native scrolling at 3px or more. The browser and operating system control when an enabled scrollbar is visible. Leave `overflow-y: auto` as the fallback if JavaScript, `ResizeObserver`, or `overflow-y: clip` is unavailable.

```html
<div class="scroll-threshold" role="region" aria-label="Activity">
  <div class="scroll-threshold__content">
    <p>Activity appears here.</p>
  </div>
</div>
```

```css
.scroll-threshold {
  max-height: 20rem;
  padding: 0;
  border: 0;
  overflow-x: visible;
  overflow-y: auto;
}
.scroll-threshold[data-scrollable="false"] { overflow-y: clip; }
.scroll-threshold__content {
  display: flow-root;
  padding: 8px;
  overflow-wrap: anywhere;
}
```

```js
function watchScrollThreshold(port, content) {
  if (!("ResizeObserver" in window) || !CSS.supports("overflow-y", "clip")) return () => {};

  function update() {
    const overflow = content.getBoundingClientRect().bottom + port.scrollTop - port.getBoundingClientRect().bottom;
    const isScrollable = overflow >= 3;
    const scrollable = isScrollable ? "true" : "false";
    if (port.dataset.scrollable !== scrollable) port.dataset.scrollable = scrollable;
    if (isScrollable) port.setAttribute("tabindex", "0");
    else port.removeAttribute("tabindex");
  }

  const observer = new ResizeObserver(update);
  observer.observe(port, { box: "border-box" });
  observer.observe(content, { box: "border-box" });
  update();

  return () => {
    observer.disconnect();
    delete port.dataset.scrollable;
    port.removeAttribute("tabindex");
  };
}

const port = document.querySelector(".scroll-threshold");
const stopWatching = watchScrollThreshold(port, port.firstElementChild);
```

Start watching after the region is mounted and call `stopWatching()` when it is removed. The example measures fractional CSS pixels, including while scrolled, and responds to changes in the region or content size. Keep the scrollport borderless and unpadded; the single normal-flow wrapper must enclose all content, with no descendants extending past it. Don't transform or apply CSS `zoom` to it or its ancestors. Horizontal overflow remains visible when vertical scrolling is off; reflow it or give wide content its own horizontal scroller inside the wrapper. The trailing padding must cover both the sub-3px overflow and the farthest reach of any focus outline or other essential visual ink. The 8px above accommodates a 4px focus treatment; increase it if necessary. If those constraints cannot be met, adapt the measurement and layout or keep native scrolling so no content becomes unreachable. Check changes in content, available size, focus, and scrollbar width on the target platforms.

## Checkbox, radio, switch

```css
.check { display: inline-flex; align-items: center; gap: var(--sp-3); min-height: 44px; cursor: pointer; font-size: var(--text-sm); }
.check input { appearance: none; width: 20px; height: 20px; margin: 0; border: 1.5px solid var(--color-border-strong); background: var(--color-surface);
  display: grid; place-content: center; transition: background var(--dur-fast), border-color var(--dur-fast); }
.check input[type="checkbox"] { border-radius: 5px; }
.check input[type="radio"] { border-radius: 50%; }
@media (hover: hover) and (pointer: fine) {
  .check input:hover { border-color: var(--color-primary-ui); }
}
.check input:checked { background: var(--color-primary); border-color: var(--color-primary); }
.check input[type="checkbox"]:checked::before { content: ""; width: 10px; height: 6px; border: 2px solid var(--color-on-primary); border-top: 0; border-right: 0; rotate: -45deg; translate: 0 -1px; }
.check input[type="radio"]:checked::before { content: ""; width: 8px; height: 8px; border-radius: 50%; background: var(--color-on-primary); }
.check input:disabled { opacity: .5; cursor: not-allowed; }

.switch { position: relative; width: 44px; height: 26px; appearance: none; margin: 0; border-radius: 999px; background: var(--color-border-strong); cursor: pointer; transition: background var(--dur-base) var(--ease-out); }
.switch::before { content: ""; position: absolute; top: 3px; left: 3px; width: 20px; height: 20px; border-radius: 50%; background: var(--color-surface); box-shadow: var(--shadow-1); transition: translate var(--dur-base) var(--ease-out); }
.switch::after { content: ""; position: absolute; inset: -9px 0; }
.switch:checked { background: var(--color-primary); }
.switch:checked::before { translate: 18px 0; }
```

## Card

```css
.card { background: var(--color-surface); border-radius: var(--radius-lg); overflow: hidden;
  box-shadow: var(--shadow-2); transition: transform var(--dur-base) var(--ease-out), box-shadow var(--dur-base) var(--ease-out); }
.card--border { box-shadow: none; border: 1px solid var(--color-border); }      /* flat/minimal personalities */
.card--tinted { box-shadow: none; background: var(--color-bg-subtle); }
a.card, .card[role="link"] { display: block; color: inherit; text-decoration: none; cursor: pointer; }
@media (hover: hover) and (pointer: fine) {
  .card.is-interactive:hover { transform: translateY(-2px); box-shadow: var(--shadow-3); }
}
@media (prefers-reduced-motion: reduce) {
  .card.is-interactive:hover { transform: none; }
}
.card.is-interactive:active { transform: translateY(0); }
.card__media { aspect-ratio: 4 / 3; background: var(--color-bg-subtle); display: grid; place-items: center; color: var(--color-text-disabled); }
.card__media img { width: 100%; height: 100%; object-fit: cover; }
.card__body { padding: var(--sp-5); display: grid; gap: var(--sp-2); }
.card__title { font-size: var(--text-lg); font-weight: 600; line-height: var(--leading-snug);
  display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.card__meta { font-size: var(--text-sm); color: var(--color-text-muted); display: flex; gap: var(--sp-3); flex-wrap: wrap; }
.card__footer { display: flex; align-items: center; justify-content: space-between; padding-top: var(--sp-2); }
.card__price { font-weight: 700; font-variant-numeric: tabular-nums; }
.card-grid { display: grid; gap: var(--sp-6); grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); }
```
Secondary actions inside a clickable card: `onClick={e => e.stopPropagation()}` and make them real buttons.

## Mobile tab bar

```css
.tabbar { position: fixed; inset-inline: 0; bottom: 0; z-index: 40;
  display: grid; grid-auto-flow: column; grid-auto-columns: 1fr;
  height: calc(60px + env(safe-area-inset-bottom)); padding-bottom: env(safe-area-inset-bottom);
  background: color-mix(in srgb, var(--color-surface) 88%, transparent); backdrop-filter: saturate(180%) blur(16px);
  border-top: 1px solid var(--color-border); }
.tabbar__item { display: grid; place-items: center; align-content: center; gap: 4px; padding-top: 6px;
  color: var(--color-text-muted); font-size: 11px; font-weight: 500; text-decoration: none; -webkit-tap-highlight-color: transparent; }
.tabbar__item svg { width: 24px; height: 24px; transition: transform var(--dur-fast) var(--ease-out); }
@media (prefers-reduced-motion: no-preference) {
  .tabbar__item:active svg { transform: scale(.92); }
}
.tabbar__item[aria-current="page"] { color: var(--color-primary); }
/* swap line icon for filled icon on active via two <svg>s or icon font variant */
```
Labels for all tabs or for none. 3–5 items.

## Desktop top nav

```css
.nav { position: sticky; top: 0; z-index: 30; height: 64px;
  background: color-mix(in srgb, var(--color-bg) 85%, transparent); backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--color-border); }
.nav__inner { height: 100%; display: flex; align-items: center; gap: var(--sp-8); }
.nav__logo { margin-right: auto; }
.nav__links { display: flex; gap: var(--sp-6); }
.nav__link { color: var(--color-text-muted); text-decoration: none; font-weight: 500; font-size: var(--text-sm); padding: 8px 0; position: relative; }
@media (hover: hover) and (pointer: fine) {
  .nav__link:hover { color: var(--color-text); }
}
.nav__link[aria-current="page"] { color: var(--color-text); }
.nav__link[aria-current="page"]::after { content: ""; position: absolute; left: 0; right: 0; bottom: -2px; height: 2px; border-radius: 2px; background: var(--color-primary-ui); }
.nav__cta { margin-left: var(--sp-2); }   /* buttons last; spacing measured to the button edge */
```

## App sidebar

```css
.sidebar { width: 260px; height: 100dvh; position: sticky; top: 0; display: flex; flex-direction: column;
  padding: var(--sp-4); gap: var(--sp-1); background: var(--color-bg-subtle); border-right: 1px solid var(--color-border); }
.sidebar__section { font-size: 11px; font-weight: 600; letter-spacing: var(--tracking-caps); text-transform: uppercase; color: var(--color-text-muted); padding: var(--sp-4) var(--sp-3) var(--sp-1); }
.sidebar__item { display: flex; align-items: center; gap: var(--sp-3); min-height: 44px; padding-inline: var(--sp-3);
  border-radius: var(--radius-md); color: var(--color-text-muted); font-size: var(--text-sm); font-weight: 500; text-decoration: none; }
.sidebar__item svg { width: 20px; height: 20px; }
@media (hover: hover) and (pointer: fine) {
  .sidebar__item:hover { background: var(--color-surface); color: var(--color-text); }
}
.sidebar__item[aria-current="page"] { background: var(--color-primary-subtle); color: var(--color-primary-subtle-text); }
.sidebar__bottom { margin-top: auto; }
.sidebar.is-collapsed { width: 72px; } .sidebar.is-collapsed .sidebar__item span { display: none; }
```

## Modal

```css
.backdrop { position: fixed; inset: 0; z-index: 50; background: var(--color-scrim, rgba(17,20,24,.55));
  display: grid; place-items: center; padding: var(--sp-5);
  opacity: 0; pointer-events: none; transition: opacity var(--dur-base) var(--ease-out); }
.backdrop[data-open="true"] { opacity: 1; pointer-events: auto; }
.modal { width: min(100%, 520px); background: var(--color-surface); border-radius: var(--radius-lg); box-shadow: var(--shadow-3);
  padding: var(--sp-6); display: grid; gap: var(--sp-4);
  opacity: 0; transform: translateY(12px) scale(0.97);
  transition: opacity var(--dur-slow) var(--ease-out), transform var(--dur-slow) var(--ease-out); }
.backdrop[data-open="true"] .modal { opacity: 1; transform: translateY(0) scale(1); }
.modal__title { font-size: var(--text-xl); font-weight: 600; }
.modal__body { color: var(--color-text-muted); }
.modal__actions { display: flex; justify-content: flex-end; gap: var(--sp-3); padding-top: var(--sp-2); }
@media (prefers-reduced-motion: reduce) {
  .backdrop, .modal { transition: none; transform: none; }
}
@media (max-width: 480px) { .backdrop { place-items: end center; padding: 0; } .modal { border-radius: var(--radius-lg) var(--radius-lg) 0 0; } }
```
`role="dialog" aria-modal="true" aria-labelledby`, focus trap, Esc closes, return focus to trigger. Name the object in the title; buttons name the action.

## Toast

```css
.toast { position: fixed; bottom: calc(var(--sp-6) + env(safe-area-inset-bottom)); left: 50%; translate: -50% 0; z-index: 60;
  display: flex; align-items: center; gap: var(--sp-3); padding: var(--sp-3) var(--sp-4);
  background: var(--color-surface); color: var(--color-text); border: 1px solid var(--color-border-strong);
  border-radius: var(--radius-md); box-shadow: var(--shadow-3);
  font-size: var(--text-sm); animation: toast-in var(--dur-base) var(--ease-out); }
.toast .btn--link { color: var(--color-primary); }
@keyframes toast-in { from { opacity: 0; translate: -50% 8px; } }
@media (prefers-reduced-motion: reduce) { .toast { animation: none; } }
```
3–5 s, pause on hover, include Undo for destructive actions.

## Data table

```css
.table { width: 100%; border-collapse: separate; border-spacing: 0; font-size: var(--text-sm); font-variant-numeric: tabular-nums; }
.table th { position: sticky; top: 0; background: var(--color-bg-subtle); text-align: left; font-weight: 600; color: var(--color-text-muted);
  font-size: 12px; letter-spacing: .02em; padding: 10px var(--sp-4); border-bottom: 1px solid var(--color-border); }
.table td { padding: 12px var(--sp-4); border-bottom: 1px solid var(--color-border); height: 48px; vertical-align: middle; }
.table th.num, .table td.num { text-align: right; }
@media (hover: hover) and (pointer: fine) {
  .table tbody tr:hover { background: var(--color-bg-subtle); }
}
.table tr[aria-selected="true"] { background: var(--color-primary-subtle); }
.badge { display: inline-flex; align-items: center; gap: 6px; padding: 2px 10px; border-radius: 999px; font-size: 12px; font-weight: 500; }
.badge--success { background: var(--color-success-subtle); color: var(--color-success-text); }
.badge--warning { background: var(--color-warning-subtle); color: var(--color-warning-text); }
.badge--danger  { background: var(--color-danger-subtle);  color: var(--color-danger-text); }
.badge::before { content: ""; width: 6px; height: 6px; border-radius: 50%; background: currentColor; }  /* not color-only */
```

## Skeleton loading

```css
.skeleton { background: linear-gradient(90deg, var(--color-bg-subtle) 25%, var(--color-border) 37%, var(--color-bg-subtle) 63%);
  background-size: 400% 100%; animation: shimmer 1.4s ease infinite; border-radius: var(--radius-sm); }
.skeleton--text { height: 14px; width: 70%; } .skeleton--title { height: 20px; width: 50%; } .skeleton--media { aspect-ratio: 4/3; }
@keyframes shimmer { 0% { background-position: 100% 0; } 100% { background-position: 0 0; } }
@media (prefers-reduced-motion: reduce) { .skeleton { animation: none; } }
```
Match skeleton shapes to the real layout so nothing jumps when content lands.

## Empty state

```css
.empty { display: grid; place-items: center; text-align: center; gap: var(--sp-3); padding: var(--sp-16) var(--sp-6); max-width: 400px; margin-inline: auto; }
.empty__art { width: 120px; color: var(--color-text-disabled); }
.empty__title { font-size: var(--text-lg); font-weight: 600; }
.empty__body { color: var(--color-text-muted); font-size: var(--text-sm); }
```
Art → one-line headline → one sentence → one primary action.

## Utilities

```css
.stack  { display: grid; gap: var(--sp-4); }            /* vertical rhythm */
.stack--lg { gap: var(--sp-8); }                         /* between groups */
.cluster { display: flex; flex-wrap: wrap; gap: var(--sp-3); align-items: center; }
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
.hero-overlay { position: relative; }
.hero-overlay::after { content: ""; position: absolute; inset: 0; background: var(--color-scrim, rgba(17,20,24,.55)); }
.hero-overlay > * { position: relative; z-index: 1; }
```

## Tailwind mapping

If the project uses Tailwind, map semantic role tokens in `tailwind.config.js` rather than raw grays in components:

```js
theme: { extend: {
  colors: { bg: 'var(--color-bg)', surface: 'var(--color-surface)', border: 'var(--color-border)',
            text: { DEFAULT: 'var(--color-text)', muted: 'var(--color-text-muted)' },
            primary: { DEFAULT: 'var(--color-primary)', hover: 'var(--color-primary-hover)', subtle: 'var(--color-primary-subtle)', ui: 'var(--color-primary-ui)' } },
  borderRadius: { md: 'var(--radius-md)', lg: 'var(--radius-lg)' },
  boxShadow: { 1: 'var(--shadow-1)', 2: 'var(--shadow-2)', 3: 'var(--shadow-3)', primary: 'var(--shadow-primary)' },
  transitionTimingFunction: { out: 'var(--ease-out)' },
}}
```
