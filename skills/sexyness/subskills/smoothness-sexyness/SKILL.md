---
name: smoothness-sexyness
description: >-
  Improve UI interaction continuity, async feedback, state preservation, motion,
  transitions, and micro-interactions. Use for smoothness, animation polish,
  loading/recovery flows, rapid-input bugs, or a requested motion overhaul.
  Covers both motion and non-animated responsiveness. Not a video-rendering
  workflow or a substitute for measured runtime optimization.
disable-model-invocation: true
---

# Smoothness Sexyness

Make state changes clear and controls responsive. Motion is one tool, not the objective.

## Inspect the real flow

Exercise normal use, rapid input, mistakes, slow work, and recovery. Identify waiting, jumps, stale responses, double submission, lost focus, awkward scroll, and lost drafts. Preserve scroll, selection, filters, focus, and progress where users expect continuity. Keep hit areas and control dimensions stable. For review-only requests, report findings without changing files. Preserve accessibility, reduced-motion behavior, and platform requirements; a full accessibility audit is a separate scope.

## Perceived latency and async correctness

**Perceived latency** is how long the wait feels to the person using the UI.
Acknowledge input immediately, even when usable results or completion take longer.
Debounce expensive work, not typing feedback. Use a skeleton, pending state, or
progress indicator when it explains the wait; none proves the work got faster.
Use [performance-sexyness](../performance-sexyness/SKILL.md) to measure and fix
runtime bottlenecks.

**Optimistic UI** shows a provisional result before the server confirms it.
Use it for low-risk, reversible changes such as a like or toggle. Make pending
state clear where it matters; reconcile with the authoritative result or roll
back with a useful error and recovery action. For consequential operations such
as payments, show pending rather than success until confirmed.

Prevent duplicate mutations and ignore obsolete responses using request identity,
versioning, or the existing equivalent. Client cancellation does not undo a
server mutation; reconcile and use appropriate idempotency before retrying or
claiming cancellation completed.

Preserve drafts and useful partial progress. Keep errors local with a clear retry, undo, exit, or next action. Onboarding should reach a useful outcome, not a tour with no task value. Prefetch only when reuse justifies bandwidth and invalidation. Clean up timers, observers, listeners, and subscriptions on cancellation or unmount.

## Motion that serves the task

Map each animated change to feedback, orientation, continuity, attention, or a justified expressive moment. Cut motion that does not help the task. Prefer existing platform primitives over a new dependency.

- Acknowledge immediately; keep standard control and dialog transitions under 300ms. Larger page changes can take longer but must not block input. Skip transitions for keyboard shortcuts and very frequent actions when they slow use. Tune to distance, content, and device rather than adding delay.
- Default to `ease-out` for entrances **and exits** (fast start, settle), `ease-in-out` for on-screen movement or shape changes, and linear for continuous motion such as spinners. Purposeful exceptions are fine; gesture releases should follow the user's velocity rather than a fixed clock.
- Make reversible transitions interruptible from their current state. New input must not queue obsolete animations or leave stale selection. Prefer transform and opacity for movement; profile layout, masks, filters, and other effects where needed. Avoid forced reflow and layout jumps.
- Use shared elements or FLIP when they clarify where something moved; bound staggers and avoid repeated reveals. Operational and reading surfaces must not delay tasks with entrance sequences. Keep content visible if animation scripts fail. Release temporary `will-change` and stop offscreen loops.
- Respect user/system reduced-motion preferences. Skip shakes, scaling, slides, and spring travel in reduced motion and show the result directly. Preserve understandable errors, focus, position, and feedback without motion or color alone.

For components and gestures, read only the applicable parts of
[motion and gesture recipes](references/motion-and-gestures.md). For repeated
parameter comparisons on a real component, use the [visual tuning setup](../design-sexyness/references/visual-tuning.md)
with identical start and input conditions, then verify timing, interruption, and
reduced motion here. The optional [expressive techniques](references/motion-and-gestures.md#optional-expressive-and-game-like-techniques)
cover coyote time, hitstop, and impact frames; they are not defaults.

## Verification gate

Test applicable cases through the real UI, not just a still screenshot:

1. Press/release and cancellation, repeated clicks, rapid tab changes, and keyboard, pointer, and touch input.
2. A slow old request finishing after a newer fast request; repeated submission, navigation during work, and failure after an optimistic update.
3. Focus, scroll, drafts, and active-state continuity after completion or failure; errors and recovery remain understandable.
4. Applicable component cases: forward/back, open/close, theme switching, tooltip exploration, flicks, and dragging past both edges. Repeat with reduced motion.
5. Narrow layouts, slow conditions, and target-device performance. Record motion under load and inspect actual dropped frames or rendering work instead of assuming compositor behavior.

No stuck state, stale overwrite, accidental duplicate mutation, hidden failure, or hover/loading jump should remain in the changed flow. Report which applicable rules were applied or skipped and why, what was observed, and what was not tested.
