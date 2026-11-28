---
name: ui-ux-animation-principles
description: Apply 19 UI/UX animation and interaction principles to make interfaces clear, responsive, natural, and easy to use. Use this skill when building, auditing, or improving UI motion, feedback, navigation, and animated controls.
---

# UI/UX Animation Principles

## Goal
Build interfaces that respond clearly, move naturally, and help people complete tasks. Use animation to explain a change or reinforce an action, not as decoration that slows work.

## When to use this skill
Apply the relevant rules when designing or reviewing navigation, menus, buttons, forms, loading states, cards, carousels, panels, gestures, lists, success feedback, and repeated tasks.

## The 19 principles from the video

1. **Exaggeration**
   - Make important feedback more visible than a real-life movement would be.
   - Example: shake the passcode lock on an incorrect entry, not only the text.
   - Keep the effect short and clear.

2. **Origin awareness**
   - Open a panel or menu from the control that caused it to appear.
   - The animated element should feel connected to the user's action, not appear from nowhere.

3. **Staggering**
   - Introduce related items in sequence, not all at once.
   - Use a small gap between items to show order and keep the group easy to follow.

4. **Squash and stretch**
   - Use small changes in scale or shape to make an interaction feel flexible and soft.
   - Keep labels and controls readable during the effect.

5. **Rubber banding**
   - Add resistance when a user drags past a valid limit.
   - Let the content stretch a little and spring back to its valid position.

6. **Doherty threshold**
   - Aim to show a response within 400 ms so the interface does not feel unresponsive.
   - Show immediate acknowledgment for actions that need more processing time.

7. **Anticipation**
   - Use a brief preparatory movement before an important motion.
   - The movement should help the user expect what happens next.

8. **Fitts's law**
   - Make frequent or important targets large and easy to reach.
   - Place the next action near the user's current point of interaction when appropriate.

9. **Slow in, slow out**
   - Ease the start and end of motion instead of moving at a constant speed.
   - Use motion that feels controlled and natural.

10. **Hick's law**
    - Reduce unnecessary choices in menus and decision steps.
    - Show the most useful options first; move less common options into a secondary place when appropriate.

11. **Follow-through**
    - Let small details continue moving briefly after the main element stops.
    - The secondary movement should support the primary motion, not compete with it.

12. **Arcs**
    - Use curved movement paths when an element represents a physical or spatial action.
    - Use straight motion when it is clearer for the task.

13. **Von Restorff effect**
    - Make the primary choice visually distinct from its neighbors.
    - Use contrast, size, spacing, or position to help users find it.

14. **Timing**
    - Keep common UI transitions short; the video's suggested target is under 300 ms.
    - Adjust timing to the distance, purpose, and complexity of the animation.

15. **Interruptible motion**
    - Allow a new interaction to interrupt or reverse an animation already in progress.
    - Do not require users to wait for motion to finish before they can act.

16. **Secondary action**
    - Add a small supporting animation to reinforce the main feedback.
    - Example: when a user likes a post, a short burst reinforces the heart change.

17. **Solid drawing**
    - Give flat elements subtle depth when it improves the interaction.
    - Example: let a card or cover tilt toward the cursor.

18. **Frequency of use**
    - Remove or reduce animation for an action that users repeat many times a day.
    - Prioritize speed and consistency over repeated visual effects.

19. **Peak-end rule**
    - Make the completion state clear and positive.
    - Use a short, meaningful success state for important milestones.

## Workflow for an AI coding agent

1. Identify the user task and the UI elements involved.
2. Select only the principles that directly improve this task.
3. Keep the motion consistent with existing product patterns and design tokens.
4. Implement motion with efficient rendering properties such as `transform` and `opacity` when possible.
5. Check behavior on pointer, touch, and keyboard input where applicable.
6. Test quick repeated actions, interrupted animations, error states, and success states.
7. Explain which principles you used, what changed, and which principles were not relevant.

## Review checklist

- [ ] Critical feedback is visible without being excessive.
- [ ] New elements emerge from a clear source when relevant.
- [ ] Groups appear in a useful order.
- [ ] Flexible elements have subtle squash/stretch motion when appropriate.
- [ ] Over-scroll or over-drag motion resists and returns to bounds.
- [ ] Every user action gets timely acknowledgment.
- [ ] Preparatory motion helps the user predict the next change.
- [ ] Primary targets are easy to reach and activate.
- [ ] Motion eases in and out where appropriate.
- [ ] Menus do not show unnecessary choices.
- [ ] Follow-through does not distract from the main state.
- [ ] Curved paths are used only where they improve clarity.
- [ ] Primary options stand out.
- [ ] Common transitions do not feel slow or abrupt.
- [ ] Animations can be interrupted or reversed.
- [ ] Supporting motion reinforces an action.
- [ ] Depth or tilt effects have a clear purpose.
- [ ] Frequently used actions avoid repeated slow animations.
- [ ] Completion is visible and easy to understand.

## Additional implementation and accessibility checks

These checks extend the video. They are not part of its 19 principles.

- Honor `prefers-reduced-motion`. Replace large movement or shaking with calm state changes when needed.
- Do not use animation or color alone to communicate errors, success, or selection. Give text or other clear cues.
- Preserve keyboard focus, screen-reader updates, and usable touch targets.
- Avoid flashing, large repeated movement, and unnecessary autoplay effects.
- Use animation only when it helps the task. Keep controls functional even when motion is disabled.
- Treat 400 ms response time and 300 ms animation time as guidelines from the video, not fixed requirements for every interface.
- Avoid needless layout work on each frame; prefer efficient animations and test on low-power devices.

## Expected output when applying this skill

For each review or implementation, report:

1. **Element:** The component or flow reviewed.
2. **Principle:** The relevant principle number and name.
3. **Change:** What you implemented or recommend.
4. **Reason:** How it improves clarity, speed, or feedback.
5. **Verification:** How you checked interaction, performance, and reduced-motion behavior.
