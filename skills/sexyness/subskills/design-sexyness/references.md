# Interaction timing and gesture rules

## Choose the timing

- Skip transitions for keyboard shortcuts and actions someone performs 100 or more times a day. A command palette should open ready to type and close without a fade. Keep focus and state feedback immediate.
- For pointer feedback, start with 100–160ms for buttons, 125–200ms for tooltips, and 150–250ms for dropdowns. Tooltip duration is not its hover delay: the delay decides *when* it opens; duration decides *how long* it takes to appear.
- For an entrance or exit that feels slow to respond, try `cubic-bezier(0.23, 1, 0.32, 1)`: most of the visible change happens at the start. Set a popover's `transform-origin` on the edge nearest its trigger; keep an unanchored dialog's origin centered.
- If two icons look superimposed halfway through a crossfade, try a brief blur of about `2px` on the icons alone. Drop it if it hurts legibility or frame timing.
- For an indeterminate spinner, compare two rotation speeds with the same wait. A quicker turn can feel more responsive; it isn't evidence that loading got faster.

## Follow the active pointer

- For reversible open/close states, use a CSS transition that can reverse from the current value. For a drag that can be interrupted by another drag or Escape, use a spring that preserves position and velocity. Don't restart a keyframe sequence at frame zero.
- Capture the initiating pointer with `setPointerCapture(pointerId)`. Ignore other pointer IDs until release or cancellation so a second finger can't take over the drawer.
- Dismiss a drawer on either a short, fast flick toward dismissal or a slow drag past its distance threshold. Measure velocity in explicit units and tune it on the target device. Resist travel past the bounds; settle back if neither threshold is met.
- Update the dragged element's transform directly, not an inherited CSS variable on its container. For the release, prefer a compositor-friendly transform or opacity transition over per-frame script. Record it under load and check for layout, paint, or dropped frames rather than assuming CSS runs off the main thread.

## Handle input and notification edges

- Put hover-only effects inside `@media (hover: hover) and (pointer: fine)` so taps don't leave a stuck hover state. Keep keyboard focus styles outside that query.
- Pause toast expiry while the tab is hidden. When it becomes visible, resume with the time remaining. Keep the gaps in a toast stack inside its hover region so moving to the next toast doesn't restart the timer or collapse the stack.
- Ship usable timing, easing, and styling without configuration. For shared notifications, mount one host and expose one notification call rather than requiring setup in each caller.

## Review at two speeds

Use a comparable control in a product you use regularly. Name the detail that helps: when the first frame changes, where the panel starts, or what happens when you reverse direction. Inspect your version at 0.2×–0.5× playback to catch jumps, then judge its pace at normal speed. Revisit it the next day before making a timing choice the shared default.
