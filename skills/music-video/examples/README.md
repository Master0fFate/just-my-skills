# Historical implementation example

`been-alone-until-you/` preserves a particular build: 1080×1920, 60 fps, about 3:43, 22 scenes, and a 126 BPM direction. Those are properties of that project, not targets for new work.

- `been-alone-until-you/DIRECTION.md` shows a detailed scene brief for that recording.
- `been-alone-until-you/scenes/` contains scene components and helpers in `world/`, `hooks/`, `chorus/`, `verse1/`, and `verse2/`.

Read these as historical code, not active instructions. Their persistent HUD, artist/title metadata, beat dots, timecodes, counters, title cards, lyric-led scenes, fixed counts, color reveal, camera movement, and effects are artifacts of that direction. They do not override `SKILL.md` or current references. Do not copy their lyrics, timing, visual story, or decorative UI into a new film. No new video owes the example one scene per line or an event on every beat.

Useful implementation studies include `world/Tower.tsx` for procedural architecture, `world/TwoLights.tsx` for a recurring spatial motif, `chorus/Flatline.tsx` for an authored transformation, and `hooks/ZoomO.tsx` for a transition through letter space. Borrow a mechanism only when it supports the new concept. A literal pun, counter, or fake interface is not a compulsory scene type.

The code imports shared `lib`, `components`, and `config` APIs similar to `assets/starter`, but is not a drop-in complete project. Read the current helper signatures and callers first. Replace song-specific IDs and text with verified source data only when lyrics are actually needed. Recheck timing, global/local clocks, optional helpers, deterministic seeking, and all layouts at the chosen aspect. Do not assume historical behavior remains the default.

Several scenes refer to plates such as `room`, `ceiling`, `door`, `sink`, `counter`, and `blinds`; those image files are not shipped. Acquire suitable authorized assets or redesign the shot. Do not render a missing-asset scene and call it finished.

The creative bar is a memorable, song-specific film, not fidelity to this example. Use `references/concept.md` and `references/creative-direction.md` to establish a fresh direction, then `references/production.md` to prove it and review the actual output.
