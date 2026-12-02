# Visual tuning

Use direct controls only when a visual decision needs repeated comparison. For a
simple one-time change, edit the existing token or value directly. The optional
[tuning specification](../assets/tuning-spec.json) is an example, not product
defaults. Keep the tool smaller than the decision.

## Set up a fair comparison

1. Name the decision, user benefit, and the smallest useful set of visual or
   token parameters, such as content width, spacing, type size, color, or radius.
   Reuse the project's design system and semantic tokens.
2. Render the real component in its actual page layout, with representative
   content, adjacent elements, fonts, and applicable states. Do not tune a
   disconnected copy. Capture the original values as an immutable baseline.
3. For each numeric control specify the unit, baseline, minimum, maximum, and
   step appropriate to the real token. Clamp values to the bounds before they
   reach the renderer; reject non-finite, malformed, unknown, or incompatible
   imported values, and validate units and allowed types. Never evaluate imported
   code or allow arbitrary property names or CSS to reach the renderer.
4. Use a small native panel or an existing suitable project tool. A larger tool
   needs a concrete reason. Give controls visible labels, units and current
   values; offer numeric entry when precision matters. Support keyboard use,
   visible focus, and accessible names. Keep the result unobscured.
5. Provide reset to the original baseline, including any related preview state.
   Add named presets and export only when useful; validate and clamp imports by
   the same rules as direct input. Compare baseline and candidate at the same
   viewport, content, theme, state, and other relevant conditions. Change one
   parameter group at a time and record why the choice improves the task rather
   than merely looking novel.

Visual comparison belongs here. For interaction timing, motion behavior and
reduced-motion checks, use [smoothness-sexyness](../../smoothness-sexyness/SKILL.md).
For actual runtime measurement, use
[performance-sexyness](../../performance-sexyness/SKILL.md); do not infer a
performance result from a still image or an unmeasured interaction.

## Apply and verify

Keep controls and temporary data in development/test builds or a genuinely
protected internal tool with appropriate access controls. A query parameter is
not a gate. Exclude development controls from production unless a production
editor was explicitly requested; a protected internal tool is not public
production UI.

Write chosen values into the real product tokens or configuration, then remove
temporary overrides. Open a clean production build without editor state or query
parameters and reload it; verify the chosen values persist and the panel is not
exposed. Check relevant widths, content and states, keyboard access and actual
contrast; follow the smoothness route for motion where applicable. Record what
was observed and what was not tested. If useful, use the shared
[UI review report](../../../assets/ui-review-report.md) for evidence.

The direct-tool approach is informed by [Alex Barashkov](https://www.linkedin.com/posts/barashkov-alex_dont-ask-ai-to-design-for-you-activity-7506375651881345024-y3Ob),
[Pixel Point](https://pixelpoint.io/blog/how-to-craft-personal-design-tools-with-toolcraft/),
and [Toolcraft](https://toolcraft.sh/); these are optional references, not
required dependencies.
