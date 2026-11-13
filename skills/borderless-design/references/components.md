# Components

## Start with semantics

Reuse native elements or the consumer's established accessible components. Style a real button, link, input, select, range, checkbox, table, or dialog rather than making a generic element impersonate one.

Choose a button for an operation and a link for navigation. Do not add click handlers to an entire card that contains other interactive controls. Keep names visible whenever practical; icon-only controls need an accessible name and a 44px comfortable target.

## State contract

| State | Required behavior |
| --- | --- |
| Default | Readable name, role, and identifying affordance where necessary |
| Hover | Subtle explicit fill change; never the only way to discover content |
| Focus | 3px offset `:focus-visible` outline; retain full indicator visibility |
| Pressed | Immediate fill change while activated; persistent toggles expose `aria-pressed` |
| Selected | Explicit text/check/marker and appropriate native or ARIA selection state |
| Disabled | Native `disabled` where supported; readable nearby reason if needed |
| Busy | Preserve operation name, prevent duplicates, expose busy status |
| Error | Specific text, field association when relevant, recovery action |
| Success | Factual result and scope, announced when it follows an operation |

Not every component uses every state. Define the applicable ones instead of adding meaningless ARIA attributes to static content. CSS cannot supply missing behavior or names.

## Actions

Use `.bl-button` for the inverse-neutral primary action and `.bl-button--quiet` for secondary actions. Keep one dominant action per task group. Buttons use pill geometry, wrapping labels, and at least 44px minimum height.

The primary fill differs strongly from its surroundings. A secondary quiet action uses ordinary text on a translucent floating tint with a subtle hover/pressed change; it is not another primary button at reduced opacity. Give microcontrols light elevation without duplicating the parent panel's backdrop blur. Anchor actions need hover/active selectors too, not button-only `:enabled` rules.

Use the native disabled state, not a click handler that silently does nothing. Do not rely on a disabled button's tooltip to explain unavailability. The specimen exposes Choose audio beside Appearance and associates the unavailable playback controls with the live local-file status.

A toggle uses `aria-pressed="true"` or `"false"` and a stable label. Show an additional selected mark or state word when the fill alone would carry meaning. Navigation uses `aria-current`, not `aria-pressed`.

For real asynchronous work, keep the original operation name and add a status such as “Saving”. Set `aria-busy` on the affected region and prevent duplicate submissions without losing keyboard focus. On completion, announce the actual result. Do not simulate a backend with a timeout.

## Fields and validation

Use a visible `<label for="…">`, a unique input ID, and appropriate native type, required, autocomplete, length, and range attributes. A placeholder is an optional example, not a label.

Use `.bl-field` only for input/select/textarea-style controls. Its solid identifying fill must contrast at least 3:1 with the actual composited surrounding surface. Solid fields are a functional exception, not the default material for the whole screen. Its text uses the paired field-text token; do not place muted text inside it.

Keep help and errors outside the fill. Connect them with space-separated IDs in `aria-describedby`. Set `aria-invalid="true"` only when there is an actual validation error; remove it after correction.

```html
<div class="bl-stack bl-stack--tight">
  <label for="project">Project name</label>
  <input class="bl-field" id="project" name="project" required
    minlength="3" maxlength="80" aria-describedby="project-help project-error">
  <p class="bl-text-secondary" id="project-help">Use 3–80 characters.</p>
  <p class="bl-status bl-status--danger" id="project-error" hidden></p>
</div>
```

On submission, validate all affected fields, write specific messages, and focus the first invalid field or an actionable error summary for a long form. Preserve entered values. Avoid reporting errors on untouched fields while the user is still typing.

After a failed submission, update the message when the field is corrected. Do not announce an error on every keystroke; association and a sensible focus move usually suffice. A client-only example must say that a successful result is local, not saved to a server.

## Native choices and ranges

A checkbox has a visible label and a generous clickable label area. Use a fieldset and legend for related choices; use radios for one choice from a group. Do not replace native checkmarks with faint decorative dots.

A range is a real `input type="range"` with an accessible label, explicit min/max/step, and a synchronized `<output for="…">`. Prefer visible labels; the compact player's Seek audio and Volume labels and volume output may be visually hidden without losing their associations. Keep native keyboard behavior and at least 44px block-size for the target. Associate units or an explanation with the control; use `aria-valuetext` only when the numeric value is insufficient.

Prefer native appearance and `accent-color` over custom thumb/track code. Check native necessary control cues in each supported browser, especially forced colors. Never draw a fake slider track that cannot receive keyboard input.

## Cards and compact rows

A card has one clear subject, a meaningful heading, and a small number of related facts/actions. Use `.bl-card`; reserve `.bl-card--compact` for short groups. Use `.bl-stack` and `.bl-cluster` inside instead of more card wrappers.

Profile initials can replace an unavailable image if the adjacent name identifies the person. Mark repeated decorative initials `aria-hidden="true"`. Do not include a broken avatar URL or announce the same name twice.

Compact rows align content and action, allow wrapping, and keep the text column shrinkable with `min-inline-size: 0`. Preserve the full text rather than silently truncating important facts. The specimen's account row links to the provided GitHub profile. Its media row uses an actual `HTMLAudioElement`, a labeled local file picker, and native seek/volume ranges; it does not impersonate an unavailable track.

Avoid invented counters, unexplained badges, nested blur layers, or a separate pill for every metadata value. A screenshot view pill is not permission to fabricate live statistics. A status may be plain text with a meaningful accent.

## Local media

Before a file is loaded, show “Local audio” and “Choose audio”; disable unavailable playback, seek, and volume controls. Do not invent track names, elapsed time, duration, or progress. Use `loadedmetadata`, `durationchange`, `timeupdate`, `play`, `pause`, `ended`, and `error` events to synchronize the interface, not timers.

Use a labeled `input type="file"` accepting audio. Start playback only after an explicit user action, handle rejected `play()` promises, and report unsupported files. Revoke the previous object URL on replacement and release the active one when leaving. Keep a current/duration output, native keyboard seek/volume ranges, and understandable status text. Audio stays local; choosing a file does not upload it.

Keep the desktop media row near 110–140px high: cover left, wrapping title plus seek and time in the middle, and playback plus bounded volume range in a horizontal right group. Set shrinkable tracks and `min-inline-size: 0`; do not crush the Volume label into fragments. Put Choose audio and its real file input in a small footer cluster beside Appearance. Routine live status stays visually hidden; actual errors become visible across the full media grid row with a working recovery route. On widths at or below 400px, wrap actions to another row rather than shrinking text or 44px targets.

## Navigation

Use `<nav aria-label="…">` for a named navigation region and real links for destinations. Mark the current destination with `aria-current="page"` plus a visible state cue, such as a current-page word or weight/shape distinction.

Allow navigation to wrap or use the application's accessible disclosure pattern on narrow screens. Do not invent a menu role for ordinary page links. Tabs need the complete established keyboard/selection pattern; a row of buttons is not automatically a tablist.

Keep sticky navigation from obscuring focused content. Account for its block size with scroll padding when needed, while retaining visible focus outlines.

## Tables and lists

Use semantic lists for repeated independent items. Use a real table for comparisons across shared columns; provide a caption and header associations. Align numbers consistently and keep row actions named in context.

Group with row spacing, alignment, and optional flat alternating fills, not decorative gridlines. Necessary selected-state marks are allowed. A sortable heading is a button with a meaningful name and `aria-sort` on the active column header.

For genuinely two-dimensional data, use a labeled, keyboard-scrollable overflow wrapper with a visible focus indicator. Do not hide columns or force the whole page to scroll horizontally. Use a list layout instead when column comparison is not essential.

## Dialogs and overlays

Prefer native `<dialog>` opened with `showModal()` or an established dialog component. Provide a heading referenced by `aria-labelledby`, an appropriate initial focus target, and a visible close action.

Support Escape and focus containment; do not cancel the native Escape event without a product requirement. Record the opener and return focus when the dialog closes. If that element was removed, focus the next sensible destination.

Use the raised tinted material with one backdrop blur, 24–36px rounding, and diffuse exterior shadow. A functional dimming backdrop is permitted; do not add another full-viewport blur. Reduced-transparency and unsupported modes use the solid raised fallback. Give the dialog a viewport-relative maximum block size and scroll its content when needed; include enough internal space for offset focus indicators.

Do not set `display: grid` or `display: block` unconditionally on a closed native dialog. Only its open state should participate in layout. Avoid an extra custom focus trap around a native modal dialog.

## Empty, loading, error, success

Empty states explain what belongs here and offer a real next step if one exists. Distinguish “no items yet” from “no search matches”; keep search/filter controls available for recovery.

Loading states preserve layout and the operation's name. Announce concise status with a polite live region. Use `progress` only for measured progress; use an indeterminate native progress element only when work is genuinely in progress. No fake percentages, autoplay skeleton shimmer, or permanent spinner specimens.

Error states state what failed, preserve useful data, and offer a working retry or correction route. Avoid pretending an offline example has network failures or a retry backend.

Success states state exactly what happened. For the specimen that means a validated local-only save result; it does not mean persistence, synchronization, or account creation. Keep status text until a meaningful new operation replaces it.

## Accessibility modes

Keyboard users must reach every operation in a logical order. Do not clip focus with card overflow, hide essential instructions until hover, or move focus for passive status changes.

Surface uses a native System/Glass/Solid select with visible precedence help. System is the consumer default (absent root `data-transparency`) and honors OS reduced transparency. Solid (`reduce`) always removes blur/glow and uses solid material fallbacks. Glass (`glass`) explicitly opts into transparency over only the OS reduced-transparency preference; increased contrast, forced colors, and unsupported filters still win. The Glass preview explicitly selects Glass and labels that choice in its footer. Show an actionable status near Appearance when System reduces transparency, and update it with media-query change events; report stronger fallback reasons truthfully. Reduced motion independently removes movement and transitions. Increased contrast uses solid surfaces. Forced colors restores system colors, borders, and native control edges; this is an accessibility exception, not a visual defect. Do not force palette preservation with `forced-color-adjust: none`.
