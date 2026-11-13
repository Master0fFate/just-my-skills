# Production and quality gates

Load once the direction has a thesis. Build the difficult idea first, prove it, then expand. No fixed scene count, layer stack, worker count, or render time defines quality.

## 1. Establish an honest foundation

Create the project through the route in `SKILL.md` and `stack.md`. Copy the real recording into `public/`, probe its duration, and populate the route's source data. For the full route, author authoritative `src/data/song.json` from the source even when no analysis tools are used. A silent scaffold is a preview, not a deliverable.

Map sections and phrases only as far as the evidence supports. Keep unknown BPM unknown. If lyrics are used, verify their source and distinguish line timings, estimated word timings, and checked alignment. The last lyric does not define the recording's end.

Write `DIRECTION.md`, then a sparse whole-track shot plan. Placeholder scenes are internal scaffolding; never treat a timeline full of placeholders as a finished video. Shared shot boundaries must quantize to the same frame, with no gaps or accidental overlaps.

## 2. Acquire only assets the concept needs

Footage, generated plates, procedural imagery, type, and 3D can each carry the film. Do not require plates or an image plugin. Use tools already available where practical, and request permission before installations, paid generation, or large model downloads.

For each external asset, record its actual path, source, permitted use, composition, and intended shot. Check resolution, crop, focus, horizon, visible text, and identity/brand concerns. People and performance footage are valid when authorized and appropriate. Do not invent a blanket ban to avoid thinking about the shot.

For a generated plate, describe the shot's subject, geometry, lens feeling, light direction, material, and required negative space. Avoid a universal “cinematic film grain” suffix. Inspect a candidate in the intended crop before producing a series. If generation and rendering compete for the same hardware, schedule them separately; measure rather than assume contention.

## 3. Creative proof gate

Build one representative passage that tests the hero image and hardest transformation, including a meaningful hand-off or quiet/peak contrast. Use the actual recording. Render a short moving proof and a few key stills; a contact sheet alone cannot reveal musical phrasing.

Do not scale up until:

- The hero image has a recognizable silhouette and point of view.
- The event reads without a caption explaining it.
- The timing feels tied to this passage, with space for anticipation or a hold.
- Changes in the recording have meaningful visual responses; a continuous or uniformly quiet track sustains attention through subtle development rather than an invented peak.
- Removing decorative overlays makes the idea no weaker.
- Swapping in an unrelated recording would damage the visual logic.
- In lyric-led work, featured phrases have visible environmental consequences driven by the same authored events as the type. Changing only the caption over an unchanged background loop fails.
- For an energetic brief, at least two different lyric/environment actions read clearly at normal speed. Slow wallpaper, static plates with only a pan, flat random dots, muddy detail, or effects hiding small type fail the background-quality gate in [lyrics drive the world](lyric-worlds.md).

A failed gate means revise and review, not assign a fictional numerical quality score. A render that compiles but feels generic has failed the creative gate.

## 4. Expand coherently

Build the main visual families and their changed states, then connect the track. Prioritize the defining moments and the ending rather than spending all effort on an introductory effect. Inspect neighboring shots together; an attractive scene can still damage the film's pacing.

If collaboration is available and authorized, split bounded visual families after the proof is accepted. Give each builder the direction, relevant source ranges, actual helper APIs, owned files, asset paths, adjacent shot hand-offs, and acceptance criteria. Keep shared config, song data, `Video.tsx`, and `Root.tsx` under one integrator. There is no mandatory agent count or predicted completion time.

A useful bounded brief names the shot's purpose, first image, action, camera or deliberate stillness, selected sync event, changed return, and exit. Do not brief “make it premium” or require literal puns for every line. Each builder reports reviewed frames/ranges, remaining issues, and requested shared changes. The director still reviews the integrated result.

## 5. Whole-film direction gate

Review in order, with the recording, not just as isolated screenshots:

- Opening: a deliberate image or deliberate darkness, not accidental blank scaffolding. Make any feed thumbnail separately if needed; it need not dictate the film's first frame.
- Pacing: shots have purpose; holds and cuts follow phrasing rather than an automatic beat/line rule.
- Identity: material, shape, space, and motion remain authored across different scenes.
- Development: repeated choruses change meaning or state, not just effect intensity.
- Focal hierarchy: the image survives at delivery size; text, if present, is readable and necessary.
- Restraint: no persistent HUD, song metadata, beat dots, VU, chyron, fake labels, or stickers unless specifically requested or justified within the concept.
- Ending: the final passage earns its place and preserves the recording's tail; no compulsory title card.

If full audiovisual review is unavailable, report that limit. Do not replace listening with a claim that an energy curve proves the edit works.

## 6. Technical and comfort gate

Run the project typecheck. Inspect first/last frames, both sides of every cut, selected entrances, and consecutive frames around difficult motion. Verify direct seeking at nonzero global times, especially nested sequences and late-song audio reactivity.

For lyric-led proofs, compare two authored actions at the same frame with identical particle seeds; the environment must change spatially. Temporarily hide the text to inspect that event, then restore it and verify the shared trigger and reading area. This checks a real coupling path rather than a promise in the direction document.

Check actual source playback once, source/output duration, missing assets, unwanted clipping, font readiness, wrong crops, black gaps, accidental double audio, and unintentional texture flicker. Deterministic animation can still contain unpleasant jitter; reproducible is not the same as comfortable.

Avoid full-screen flashes and rapid contrast inversions by default. Small opacity, short duration, or a chosen flashes-per-second number does not certify safety. If intense flashing is explicitly part of the brief, use appropriate specialist assessment and offer a restrained alternative; do not claim medical safety.

## 7. Render and delivery gate

Use the commands in `stack.md`. Render a representative sample to measure local throughput; include a difficult scene and a transition. Estimate from measured frames per second and explain that scene complexity can change the result. No GPU-specific render-speed promise.

Render the complete source-duration master. Check the exported file's duration, streams, dimensions, frame rate, file size, and full decode. Watch output motion with sound, including the first/last seconds and transitions. A successful decode proves file integrity, not direction or sync quality.

Make destination-specific derivatives only when requested or required by verified upload constraints; see `platforms.md`. Never silently replace the master with a short cut. Give the user file paths, a short explanation of the chosen idea, what was actually checked, and what remains unreviewed. Delete only disposable review artifacts you created; preserve source files, requested deliverables, and other workers' files.
