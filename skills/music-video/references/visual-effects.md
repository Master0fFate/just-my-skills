# Effects that serve the image

Load when the chosen image needs a material treatment, compositing event, or optical finish. Clean digital work is not inherently cheap, and analog damage is not inherently authored. Begin with a strong untreated composition.

## Assign a job before an effect

Name the visible cause and the desired consequence. Refraction might make a barrier hard to perceive; a shadow might reveal an unseen object; a small bloom might separate a light source from its surroundings. “The chorus needs more stuff” is not a useful effect brief.

Prefer one coherent material system over a stack of unrelated filters. It can change with the song, but the audience should recognize why. Do not use a fixed four-layer architecture. Footage alone, procedural geometry alone, type alone, or a carefully combined image can be complete.

## Practical treatments

### A light moving through a material

Build a stable base surface, a restrained illuminated region, and an occlusion mask. Animate the source across the mask over a phrase; keep the camera fixed so changes in thickness become visible. Add a small local bloom only around the brightest source, not a white overlay across the frame. At the arrival, reveal a new opening rather than flashing the screen. In 2D, use layered masks and gradients; in 3D, control light size, roughness, and exposure before adding post-processing.

### A collage that physically changes

Separate foreground pieces from their backing. Give the pieces consistent paper thickness, shadow direction, and hinge or tear edges. Animate one meaningful peel, fold, or registration shift, then hold its result. Photocopy compression or halftone can belong to the material, but random stickers and frame-wide jitter do not explain an action. Use repeatable authored states so direct seeking lands on the correct fold without simulation warm-up.

### A depth reveal from a flat image

Split a plate into a small number of intentional depth layers. Fill exposed edges before moving them. Use a restrained lateral move with foreground occlusion to reveal depth, then stop before parallax exposes the composite. Match the next shot on a dominant shape. Avoid large zooms that simply enlarge a low-resolution plate or rely on grain to hide defects.

### An interruption with consequences

If damage or glitch belongs in the concept, attach it to an object or transition. For example, briefly misregister a reflection while the physical subject stays coherent, then retain a changed reflection afterward. Use a selected source cue, a bounded region, and a designed recovery. A periodic tracking bar every few seconds is a timer loop, not a narrative event.

## Optional finish vocabulary

Grain can bind composited sources; check it at output size after compression. Vignette can direct attention, but may crush important edge detail. Chromatic separation can describe a specific lens or instability, but often harms small type. Scanlines and CRT curvature imply a display surface; use them when that surface matters, not as an ambient quality upgrade.

The starter's `Grade` and `Hud` are optional helpers, not required global layers. Keep them disabled unless the direction calls for their actual output. Enabling `Hud` adds track metadata, timing, and beat graphics; do not substitute generic labels if the brief does not want these. Do not duplicate grade layers across scenes.

## Deterministic does not mean pleasant

Derive procedural changes from source/global or shot-local time as appropriate. Use seeded randomness or sampled noise; no timers, `Math.random()`, CSS animation clocks, or state advanced from previously rendered frames. A seeded noise pattern can still shimmer distractingly, alias, or obscure the focal subject. Watch consecutive frames and encoded motion, not only stills.

For intentional texture motion, choose temporal behavior appropriate to the material: a stationary surface texture, a slowly moving medium, or a discrete authored change. Do not describe reseeding every few frames as automatically flicker-free. Budget large blurs, layered shadows, high-resolution displacement, and overlapping WebGL canvases by measuring sample renders.

## Comfort and review

Avoid full-screen flashes, strobes, and rapid contrast inversions by default. Prefer spatial reveals, controlled movement, local light changes, or cuts between similarly exposed images. Opacity and intensity alone do not establish safety; neither does a blanket “four flashes per second” rule.

When flashing is explicitly requested, consider area, luminance, saturated color, repetition, duration, and viewing conditions with appropriate specialist guidance. Do not certify safety from code inspection. Offer a restrained version and state what assessment was actually performed.

Review the untreated image beside the finished image. Keep an effect only if it strengthens focal hierarchy, material, spatial logic, or a purposeful transition. If removing it improves the shot, remove it from the project rather than defending the effort spent on it.
