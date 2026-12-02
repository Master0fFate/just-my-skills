# Motion and gesture recipes

Optional recipes for the relevant component or expressive brief, not a checklist of effects to add. The [smoothness skill](../SKILL.md) owns the timing and easing defaults, async truth, and verification gate.

## Components and transitions

For pointer feedback, starting points are 100–160 ms for buttons, 125–200 ms for
tooltips, and 150–250 ms for dropdowns. Those are transition durations, not
input delays. For a fast start and gentle settle, try `cubic-bezier(.23,1,.32,1)`.

- **Entrances:** Where scale explains origin, start near `scale(0.97)` and settle at `1`, not from zero. Set a popover's transform origin at the edge nearest its trigger; center an unanchored dialog.
- **Buttons:** Scale to `0.97` while pressed and return on release or cancellation. Retain a visible pressed fill or border without motion.
- **Password errors:** Associate a persistent explanatory message with the field. A short gentle shake may draw attention, but shaking or red alone does not explain an error.
- **Steppers:** Slide forward and backward from opposite sides, following reading direction, while keeping the current step labeled.
- **Accordions:** Where `@supports (interpolate-size: allow-keywords)` passes, opt into intrinsic-size interpolation; otherwise open and close immediately. Keep expanded state and keyboard access correct.
- **Position:** Move with transforms rather than animating `top` or `left`. Reserve layout animation for changes that must move surrounding content, such as an expanding panel.
- **Theme switches:** Disable affected transitions before changing theme values; restore them after the browser applies the styles so unrelated controls do not animate through intermediate colors.
- **Tooltip groups:** Delay the first tooltip, then show neighboring tooltips immediately while exploring; reset after leaving and pausing. Support keyboard focus as well as hover. Duration and hover delay are different decisions.
- If icon crossfades appear superimposed, a brief blur on the icons alone may help; omit it if legibility or frame timing suffers. A quicker spinner rotation can feel responsive, but does not make loading faster.

## Input, drag, and notifications

For reversible open/close states use a transition that reverses from its current value, not a keyframe restart. Track the finger while dragging. Capture the initiating pointer with `setPointerCapture(pointerId)` and ignore other pointer IDs until release or cancellation. A new drag or Escape should interrupt the release, preserving position and velocity where possible.

Dismiss a drawer on either a short fast flick toward dismissal or a slow drag beyond its distance threshold. Measure velocity in explicit units and tune on target devices. For a flick release use a damped spring seeded with release velocity, not a fixed-duration replay. For carousel edges, progressively resist travel beyond the first or last item and settle to the nearest valid edge on release or cancellation. Keep previous/next controls usable without dragging. Update the dragged element's transform directly rather than an inherited CSS variable on its container. Profile the result under load; compositor execution is not guaranteed.

Put hover-only effects inside `@media (hover: hover) and (pointer: fine)` to avoid stuck touch hover; keep keyboard focus styles outside it. Pause toast expiry while the tab is hidden and resume with the remaining time. Keep gaps in a toast stack inside its hover region so moving between toasts does not restart the timer or collapse the stack. Provide usable defaults and, for shared notifications, one host and notification call rather than setup per caller.

## Optional expressive and game-like techniques

Use sparingly when the audience and task earn them, never to delay ordinary interaction or obscure meaning. Consider origin awareness, small squash/stretch, follow-through, arcs, or bounded stagger only when they clarify action or spatial relationships; keep labels readable. Clear completion, target size, and choice hierarchy matter more than extra animation.

- **Coyote time:** A small grace window after a valid input boundary, named for allowing a game character to jump just after leaving a ledge. An optional hover menu or gesture may retain a forgiving boundary briefly, but never use it for destructive actions or to bypass explicit cancellation.
- **Hitstop:** A brief pause in affected motion on impact can add weight to an expressive game-like moment. Never freeze ordinary input or the whole UI.
- **Impact frame:** A brief drawn visual accent at impact can emphasize an expressive moment; it is not a default UI treatment. Provide a reduced-motion, non-flashing equivalent and avoid flashing effects.

For reduced motion, skip travel, shake, scale and springs, and communicate the resulting state directly with persistent text or other clear cues. Preserve keyboard focus, screen-reader updates, usable touch targets, and recovery. Avoid unnecessary autoplay or repeated large movement.

## Review

Compare a familiar control and identify the helpful detail, such as the first visible response or reversal. Inspect a recording at slow speed for jumps, then judge normal speed. Exercise interruption, fast repeat input, failure and recovery, keyboard, touch and reduced motion. Check low-power devices and actual frame timing where possible. Report tested behavior separately from recommendations and untested cases.
