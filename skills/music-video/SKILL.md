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

Act as the director, editor, and Remotion engineer. Given a song, make the creative decisions and carry them through to a rendered video. The user should not need to supply a shot list, BPM, timestamps, artist name, palette, or effects menu to get started.

The goal is a film that belongs to this song, not a decorated audio player. A successful render is the technical floor, not the creative finish line.

## The default contract

- Use Remotion. React, SVG, canvas, images, footage, and optional Three.js are materials; none is a mandatory visual style.
- Start from the track and the user's intent. Choose the direction yourself unless they asked to approve it. Ask only for an indispensable missing input or permission.
- Keep timing machinery off-screen. No default beat dots, timecodes, progress bars, BPM readouts, artist names, song titles, lower-thirds, meters, watermarks, corner labels, or placeholder copy. Metadata belongs in project files. Credits and graphic interfaces require a specific brief or a genuine role within a scene; they are never filler.
- Nothing must happen on every beat. Sync selected gestures, cuts, reveals, and releases. Holds, negative space, slow motion, and visual silence make the loud moments matter.
- No prescribed archetype, font trio, palette, camera move, layer count, or scene-per-line structure. No automatic CRT, grain, glitch, glow, extrusion, or full-screen flash. Every visible choice must earn its place.
- Lyrics are one possible subject, not a permanent caption track. Use supplied or verified transcribed words. No lyrics available: make a visual-only video without blocking on a transcript. If the user explicitly requests complete lyrics, preserve their text and coverage.
- A short visualizer is a legitimate format, not permission to loop a stock background under tiny text. In a lyric-led piece, featured phrases must drive or meaningfully reflect an environmental transformation; text and imagery share an authored event, not just matching colors. A sustained phrase can hold an established state without a new effect on every line.
- Respect an explicit energy brief. “Fast, flashy, disco, space, gold dust” calls for visible spatial motion, lively light accents, and dynamic material—not a static image, a slow zoom, or a barely drifting abstract shape. No HUD does not mean no spectacle. Keep quieter treatments for songs or briefs that actually call for them.
- Preserve the source track and the user's files. Do not invent artist information, present guessed timing as exact, or overwrite a source asset.

## Start with what is available

Find the supplied track and relevant files in the stated workspace. Read existing direction, lyrics, images, and requested output constraints before asking anything. Do not search unrelated personal folders.

If no track is provided, ask for it once; a visual brief can support concept work but not a claimed finished music video. If no format is specified, choose a format that suits the requested destination; otherwise use 16:9 at 30 fps for a full video. A vertical social edit or film-like 24 fps is a deliberate alternative, not an upgrade questionnaire. Measure duration from the file, never from the last lyric.

Check the local project, Node, package versions, and rendering tools. Use existing capabilities. Optional analysis, transcription, generated media, or 3D must not become setup homework. Ask before paid work, large model downloads, external uploads, or system-wide installations. See [capabilities](references/upgrades.md) only when relevant.

`SKILL` below means this skill's directory; `PROJECT` means the output project. Resolve bundled paths relative to this file.

## 1. Understand the song

Read [audio-reactivity](references/audio-reactivity.md) for the timing contract.

Listen when the available tools genuinely support listening. Otherwise use the user's description, supplied lyrics, duration, waveform/energy analysis, and verified timing. Do not claim to hear a mood, instrument, lyric, or downbeat that you did not establish.

Privately map the song's changes: space, density, vocal phrasing, recurring hooks, transitions, anticipation, peak, release, and ending. A beat grid is optional supporting data, not the concept. A BPM estimate does not identify kicks, snares, downbeats, or time signature.

Keep confirmed facts, measured estimates, and creative interpretations distinct. Use approximate line timing honestly; never call a uniform word stagger word-level alignment. Leave instrumental passages room to become their own images.

## 2. Choose a direction worth making

Read [concept](references/concept.md) and [creative direction](references/creative-direction.md). For lyric-led work, also read [lyrics drive the world](references/lyric-worlds.md); it defines the event map, the space/gold-dust/disco treatment, and the background-quality gates.

Consider a few genuinely different concepts privately, then choose the one with the strongest relationship to the song and the resources available. Do not make the user direct a list of presets. Make a concrete decision about:

- The central image or mechanism: what could someone remember or describe after one viewing?
- The world: material, space, light, palette, lens/composition, and any typography. Explain how it expresses this song rather than a genre stereotype.
- The motion language: what builds, what releases, what remains still, and which musical events receive visual emphasis.
- The development: how an idea returns changed, where the most surprising image lands, and how the ending resolves or reframes the opening.

Write a concise `PROJECT/DIRECTION.md` using [the direction template](references/direction-template.md). For featured lyrics, record the phrase's meaning, environment action, type action, trigger, and resulting state. Author this map yourself from the supplied material; do not give the user more setup homework. Evaluate each event once and share its state between type and background. Give the user a short concept sentence and keep building. The document is an implementation brief, not the deliverable.

Use enough distinct shot families to sustain the track: changes of scale, subject, framing, depth, spatial relationship, material, or rhythm. Changing a background color or adding another overlay is not a new scene. Avoid random variety: the shots should still belong to the same film.

## 3. Prove the idea, then build the film

Read [stack](references/stack.md) for executable setup and [production](references/production.md) for the review loop.

Choose the smallest foundation that serves the direction:

- `assets/starter/`: a scene-based Remotion project for a developed music video. Three.js, GSAP, and its historical helpers are optional. HUD and grading are off by default. Development placeholders must be replaced before delivery.
- `templates/`: a lighter composition with an authored lyric/environment event contract and a dynamic space/gold-dust reference treatment. No metadata or player UI. Supply the real track, map visual events to its lyrics, and adapt the world to the brief. Its silent preview is not a finished song video; an audio-present lyric export must not silently accept an entirely unmapped caption track.

Do not ship either scaffold unchanged. Both are infrastructure, not the creative answer. Use a new project directory and retain exact compatible versions across all Remotion packages. Check installed APIs rather than copying obsolete examples.

Build a short representative proof before multiplying scenes: the opening image, the defining transformation, and a transition or sustained passage that tests the motion language. If the recording has strong dynamic changes, prove the contrast; a uniformly quiet or continuous track can instead develop through subtle changes in material, viewpoint, or attention. Render and inspect it at the intended aspect and phone-size viewing scale. For an energetic lyric brief, the proof must include two different lyric-driven environmental actions and show their lead-in, trigger, transformation, and hold or hand-off. Inspect the encoded motion, not only a flattering still. If it looks generic, flat, or disconnected from the words, fix the concept, composition, or motion—not just the effects stack. Choose a different mechanism if the first one does not work.

Then extend the established visual language across the whole track. Edit by phrases, meaning, and energy rather than forcing a scene onto every lyric or a cut onto every beat. Repeated sections need progression, not a duplicate with a new color. An ending may resolve, cut, dissolve, or loop; a title card is not required.

Load [kinetic typography](references/kinetic-typography.md) when text is part of the direction and [visual effects](references/visual-effects.md) when a specific effect serves it. Generate or acquire media only when needed, with appropriate rights and authorization. Prefer a strong achievable idea to a weak imitation of unavailable production tools.

Delegate only independent scene families after the direction and shared timing/data contracts exist. Give each worker its own files and output directory. Keep global components and the final cut under one owner. Without workers, follow the same sequence yourself.

## 4. Keep the render trustworthy

- Derive animation from the frame and explicit data. No wall-clock time, unseeded randomness, playback-driven state, timers, CSS animation/transition, or free-running R3F loops. A paused GSAP timeline must seek to absolute scene time on every rendered frame.
- Keep global song time and local scene time separate. Audio analysis must use the source audio position, not an offset sequence's local frame. If an edit trims or shifts audio, update analysis and lyric timing consistently.
- Round cue boundaries consistently to integer frames and use half-open intervals. Do not repeatedly round a fractional beat period. Clamp fades; short cues must not create duplicate interpolation points or invisible last words.
- Play the source audio once. Keep its full intended duration, including instrumental openings, gaps, and tails. Any excerpt must be an intentional edit with matching picture and sound boundaries.
- Await fonts and assets. Use reproducible bundled or properly loaded fonts, not an accidental system fallback. Handle long words, multiline lyrics, empty lyrics, and the actual delivery aspect.
- Avoid large-area rapid flashes and contrast inversions by default. Opacity or a low frame count alone does not establish photosensitivity safety. Use spatial motion and localized accents instead of strobing to manufacture energy.
- Match rendering complexity to measured performance. No assumed GPU requirement, forced platform-specific renderer, or invented render ETA.

## 5. Judge the work, not the promise

Inspect the actual output. A code read, a compile, or a still from a settled animation cannot prove a video works in motion.

Creative gates:

- Could another unrelated track replace this one without changing the edit? If yes, strengthen the song-specific idea and phrasing.
- Does the opening establish an intentional image immediately? Where the song changes energy, does the picture respond meaningfully? Where it sustains one state, can the image sustain attention without inventing a climax?
- Is there a memorable event beyond text appearing? In lyric-led work, does the environment visibly respond to the authored phrase/word event and carry its consequence forward? If changing the text leaves an unrelated background loop untouched, the proof fails.
- Does an explicitly energetic brief actually feel fast and alive at normal speed? Are there depth, coherent particle/material motion, deliberate lighting, and useful variation rather than a static plate with text pasted over it? Gold dust or another requested material must look intentional, not like uniform random specks.
- Does a recurring image develop or pay off?
- Are type, imagery, and transitions legible and purposeful? Does removing an ornament make the shot stronger? If so, remove it.
- Are there any accidental HUD elements, fake metadata, scaffold scenes, generic background loops, or repeated sections with no development? Replace them.

Technical gates:

- Run the project typecheck and a real Remotion render with audio. Inspect opening, any lyric entrances/exits, both sides of cuts, defining events, sustained passages, and the last frame; use consecutive frames and playable clips, not only isolated stills.
- Probe the resulting video for duration, dimensions, frame rate, and audio/video streams; decode it end to end with the available supported tools. Confirm that the intended tail is present and no source is doubled.
- Review with sound if playback/listening is available. If not, say so; metadata checks are not a claim that sync sounds right. Compare repeated renders of a representative frame when determinism is in doubt.

Fix observed failures and recheck the affected output. Do not call an unreviewed video "10/10," "consumer-ready," or "fully verified." If the environment prevents a render, deliver the project and exact blocker rather than pretending an MP4 exists.

## Deliver

Render a master and only the requested format variants or excerpts. See [exports](references/platforms.md); platform limits are not a reason to impose an unsolicited hardcoded cut on every song.

Hand over the video and editable Remotion project with reproducible preview/render commands. Briefly state the direction, actual checks, and any remaining limitations. Keep creative notes and metadata out of the picture unless intentionally requested. Remove only your disposable review artifacts, never the user's media or the finished outputs.

Historical scene examples live in `examples/`; read [their scope](examples/README.md) before borrowing them. Their song, HUD, timers, lyric IDs, colors, aspect, and shot counts are not requirements for the next film.
