---
name: music-video
description: >-
  Direct, build, and render original music videos in Remotion from an audio
  track or music-video brief. Use for music videos, kinetic lyrics, visualizers,
  song animations, and social edits. Own the creative decisions: a song-specific
  visual world, lyrics that drive the environment, expressive motion, selective
  musical sync, contrast, and a memorable payoff. No default HUD, beat markers, artist/title
  labels, timecodes, or preset look. Deliver a verified video, not just a plan.
---

# Music video

Act as director, editor, and Remotion engineer. Take a song from concept to a rendered, verified video without asking the user for a shot list, BPM, timestamps, artist name, palette, or effects menu. A clean render is the technical floor, not the creative finish line.

## The default contract

- Use Remotion. React, SVG, canvas, images, footage, and optional Three.js are materials; none is mandatory.
- Own creative decisions from the track and brief unless approval was requested. Ask only for an indispensable missing input or permission.
- Keep timing machinery off-screen: no default HUD, beat dots, timecodes, progress bars, BPM readouts, artist/title overlays, lower-thirds, meters, watermarks, corner labels, or placeholder copy. Credits and diegetic interfaces require a brief or a dramatic role.
- Sync selectively. Holds, negative space, slow motion, and visual silence give loud moments weight; nothing is owed to every beat.
- No prescribed archetype, font trio, palette, camera move, layer count, or scene-per-line rule, and no automatic CRT, grain, glitch, glow, extrusion, or full-screen flash. Every visible choice must earn its place.
- Lyrics are optional. Use supplied or verified transcripts; when absent, build a visual-only film without blocking on transcription. If complete lyrics are requested, preserve exact text and coverage.
- In lyric-led work, featured phrases must drive an authored environmental event shared with typography—never captions over an unrelated loop. Sustained phrases may hold an established state.
- Honor explicit energy briefs: high-energy briefs call for visible spatial motion, deliberate lighting, and dynamic material, not static plates or slow drift. No HUD never means no spectacle.
- Preserve the source track and user files. Never invent metadata, claim guessed timing as exact, or overwrite source assets.

## Start with what is available

Inspect the stated workspace for audio, direction, lyrics, media, and delivery constraints first; never search unrelated personal folders.

If no track exists, ask once (a visual brief supports concept work, not a claimed finished video). When format is unspecified, match the destination or default to 16:9 at 30 fps; vertical edits and 24 fps are deliberate alternatives. Measure duration from the audio file, never the last lyric.

Check local Node, packages, and render tools, and build with what works. Optional analysis, transcription, media generation, or 3D must not become setup homework. Ask before paid work, large downloads, external uploads, or system installs; see [capabilities](references/upgrades.md) when needed.

`SKILL` means this skill's directory; `PROJECT` means the output project. Resolve bundled paths relative to this file.

## 1. Understand the song

Read [audio-reactivity](references/audio-reactivity.md) for the timing contract.

Listen when available tools support audio perception; otherwise rely on the brief, lyrics, measured duration, waveform/energy curves, and verified cues without claiming to have heard anything unverified.

Privately map space, density, vocal phrasing, hooks, transitions, anticipation, peak, release, and ending. A beat grid is optional supporting data, and BPM never identifies kicks, snares, downbeats, or meter. Keep facts, estimates, and interpretations distinct, label approximate word timing honestly, and let instrumentals carry their own images.

## 2. Choose a direction worth making

Read [concept](references/concept.md) and [creative direction](references/creative-direction.md). For lyric-led work, also read [lyrics drive the world](references/lyric-worlds.md) for the event map and background-quality gates.

Weigh distinct concepts privately and commit to the strongest fit:

- Central image or mechanism someone remembers after one viewing.
- World: material, space, light, palette, framing, and any typography tied to this recording rather than genre cliché.
- Motion language: what builds, releases, holds still, and receives emphasis.
- Development: how a motif returns changed, where the defining image lands, and how the ending resolves or reframes the opening.

Write a concise `PROJECT/DIRECTION.md` from [the direction template](references/direction-template.md) as an implementation brief. For featured lyrics, author phrase meaning, environment action, type action, trigger, and lasting state yourself, evaluating each event once and sharing its state between type and background. Give the user a short concept sentence and keep building.

Use distinct shot families—changes of scale, subject, framing, depth, material, or rhythm—within one cohesive film. Recoloring or stacking overlays is not a new scene.

## 3. Prove the idea, then build the film

Read [stack](references/stack.md) for setup and [production](references/production.md) for review gates.

Pick the smallest foundation that fits:

- `assets/starter/`: scene-based Remotion project (`Video`). Three.js, GSAP, `Hud`, and `Grade` are optional and off by default; replace development placeholders before delivery.
- `templates/`: lighter composition (`MusicVideo`) with an authored lyric/environment event contract. Supply real audio, map visual events to lyrics, and adapt the world to the brief; audio-present lyric exports reject completely unmapped caption tracks.

Never ship either scaffold unchanged. Build in a new project directory, keep pinned Remotion versions aligned, and check installed APIs instead of copying old snippets.

Render a short representative proof before scaling: opening image, defining transformation, and a transition or sustained passage. Prove contrast on dynamic tracks, or subtle development on steady ones. For an energetic lyric brief, prove two different lyric-driven environmental actions through lead-in, trigger, transformation, and hold or hand-off. Inspect encoded motion at target aspect and phone size; if it feels generic, flat, or decoupled from the words, fix the concept, composition, or motion rather than adding effects.

Extend the proven visual language across the full track by phrase, meaning, and energy. Repeated sections must develop rather than loop. End intentionally; no title card is required.

Load [kinetic typography](references/kinetic-typography.md) when text belongs in the film and [visual effects](references/visual-effects.md) when a finish serves the image. Acquire media only when needed and authorized; prefer an achievable original mechanism over imitating unavailable tools.

Delegate only independent scene families after direction and timing/data contracts exist, with separate files and output directories per worker and one owner for global components and the final cut.

## 4. Keep the render trustworthy

- Derive every frame deterministically from frame number and explicit data: no wall-clock time, unseeded randomness, timers, playback state, CSS animations/transitions, or free-running R3F `useFrame` loops. Paused GSAP timelines must seek to absolute time every frame.
- Separate global song time from scene-local time; sample audio analysis at source position, and update analysis and lyric timing together if audio is trimmed or shifted.
- Round shared cue boundaries consistently to integer frames using half-open intervals `[startFrame, endFrame)`. Never repeatedly round a fractional beat period; clamp fades on short cues.
- Mount and play source audio once across its full intended duration, including openings, gaps, and tails.
- Await all fonts and assets; handle long words, multiline text, empty lyrics, and the actual aspect ratio.
- Avoid large-area rapid flashes and contrast inversions by default. Opacity or frame-count shortcuts do not establish photosensitivity safety; build energy with spatial motion and local accents instead.
- Match visual complexity to measured render performance; never assume GPU availability, force platform-specific renderers, or invent ETAs.

## 5. Judge the work, not the promise

Inspect actual rendered motion. Code reads, compiles, and settled stills never prove a video works.

Creative gates:

- Swap test: if an unrelated track could replace this one without breaking the edit, strengthen the song-specific idea.
- Opening and arc: deliberate opening image; real response to energy shifts, or sustained attention on steady tracks without fake climaxes.
- Lyric coupling: in lyric-led work, the environment responds visibly to authored events and carries consequences forward; unchanged loops under swapped lyrics fail.
- Energy and craft: energetic briefs feel fast and alive at normal speed, with depth, coherent material motion, deliberate lighting, and variation—not static plates or uniform specks.
- Development and restraint: motifs evolve or pay off; type and transitions stay legible; cut ornaments that weaken the shot; eliminate accidental HUDs, fake metadata, placeholders, or stagnant loops.

Technical gates:

- Run typecheck and a real Remotion render with audio. Review opening, entrances/exits, both sides of cuts, defining events, sustained passages, and the last frame via consecutive frames and playable clips.
- Probe duration, dimensions, frame rate, and streams, and decode end to end with supported tools; confirm full tail and no doubled audio.
- Review with sound when available (otherwise state the limit). Compare repeated direct-seek renders when determinism is in doubt.

Fix failures and recheck. Never call an unreviewed render "fully verified." If the environment blocks rendering, hand over the project and exact blocker.

## Deliver

Render a full-duration master and only requested variants or excerpts; see [exports](references/platforms.md). Hand over the video, editable Remotion project, reproducible preview/render commands, brief direction summary, actual checks, and limits. Delete only disposable review artifacts.

Historical scene examples live in `examples/`; read [their scope](examples/README.md) before borrowing anything—their song, HUD, timers, colors, aspect, and shot counts are not defaults.
