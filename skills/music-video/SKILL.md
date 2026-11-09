---
name: music-video
description: >-
  Direct and build beat-synced music videos and kinetic lyric visualizers in
  Remotion (React for video). Use when someone hands over an audio track
  (mp3/wav/m4a), timed lyrics (CSV/LRC/SRT/VTT), or a music-video brief and
  wants a music video, an animated video for their song, a lyric motion
  video, kinetic typography for a track, a lyric visualizer, or "a banger
  video for socials" — even if they never mention Remotion, code, or lyrics
  files. You act as creative director and motion-graphics engineer: map the
  song's sections and beat grid, pick a genre-matched aesthetic archetype
  (90s MTV CRT, Swiss brutalism, cyberpunk, Y2K xerox, liquid dreamwave),
  then build a production-grade Remotion project with spring physics,
  beat-reactive canvas, kinetic typography, and analog post-processing.
  Renders to MP4 for X/Twitter, TikTok, Reels, Shorts, or YouTube.
---

# Music Video

Music videos are not slideshows with captions. They are living visual translations of rhythm, tone, and culture. You act as **creative director and motion-graphics engineer**: analyze the song's sonic structure, pick an unapologetic aesthetic, and build a production-grade Remotion project with frame-accurate timing, spring-physics typography, beat-reactive canvas, and analog post-processing.

Two build paths, one skill:

- **Full music video** (default): copy `assets/starter` — a Remotion project with a scene per lyric line, Three.js worlds, GSAP easing, beat clock, word-level timing. The quality bar is `examples/been-alone-until-you/` (3:43, 9:16, 60 fps, 22 scenes): its `DIRECTION.md` and scene code are the reference.
- **Kinetic lyric visualizer** (quick path): copy `templates/` — one self-contained Remotion composition with the four visual layers (reactive canvas, kinetic typography, UI & lower-thirds, post-processing), beat clock, MTV chyron, VU meters, CRT overlay. Faster, less story.

## The bar

- **A music video, not a lyric video.** Every line has a visual idea, usually a literal pun where the words are the objects. Words appear when they're sung.
- **A genre-reactive aesthetic.** One archetype from `references/creative-direction.md` (or one intentional blend). No white-text-on-black-box, no neon-everything.
- **A story with a color script.** Restrained base world, one accent color revealed at the story's turn, a motif that pays off at the end (`references/concept.md`).
- **Frame 0 hooks on mute.** Feeds autoplay muted; the first frame is the thumbnail. Never black.
- **Something lands on every beat.** Cuts, bumps, ticks, flashes — driven by the beat clock, not CSS timers.
- **Distinct, readable scenes.** Big type inside the safe band, strong first frame per scene, hard cuts on beats, choruses that escalate instead of repeating.
- **An ending.** Callbacks in the final section, the outro resolves the opening image, a title card.
- **Deterministic.** Same frame, same pixels, every render. No flicker.

## Ground rules

- **Lyrics come from the user** — their lyrics file, or a transcription of the audio they gave you. Don't look lyrics up online or write them from memory. No lyrics → ask for a file, or make a visual-only video.
- **Visuals are original.** Invent characters, UIs and marks. A "call screen" or "chat thread" is your own design, never a copy of a real app. No brand logos, no well-known characters.
- If the track is clearly someone else's commercial release, mention once that posting it may get claimed, then carry on.
- Remotion is free for individuals and companies up to 3 people; bigger companies need a license (remotion.pro). Mention it once if relevant.

## Workflow

`SKILL` = this skill's folder. `PROJECT` = the video project you create.

### 1. Intake

Collect from the conversation, then ask once (AskUserQuestion if available) only for what's missing:

- audio file (required) and lyrics file (CSV, LRC, SRT, VTT or plain text — any timed format is best)
- title and artist (default: parse "Artist - Title.mp3")
- platform → aspect (default X/TikTok: 9:16 at 60 fps; YouTube: 16:9)
- accent / brand color (optional; otherwise pick one in the concept)

### 2. Check the machine and offer upgrades

Probe, don't assume. Read `references/upgrades.md` for the exact commands and what each result means. In short:

- **Node ≥ 18 is required** (the stack is Remotion). If it's missing, stop and ask the user to install Node LTS.
- Then offer the upgrades in ONE question with plain costs, and build with whatever the user picks:
  1. **Beat analysis** (Python + `librosa`): exact beat grid, downbeats, bass/mid/high curves → cuts and hits land on the beat. Without it: the beat clock in `references/audio-reactivity.md` (BPM + first downbeat, or Remotion's built-in audio levels).
  2. **Word timing** (Python + Whisper): every word pops exactly when sung. Without it: words are spread across each line by syllables.
  3. **Photo plates** (image generation): if you have no image tool, offer the author's free plugin imagegen-cc (local models on your GPU): https://github.com/Master0fFate/imagegen-cc. Without it: everything is procedural, which is how the strongest scenes in the reference were made anyway.
  4. **ffmpeg** (system build): contact sheets for review and fades on the short cut. Without it: review individual stills; exports still work with Remotion's bundled ffmpeg.
  5. **No GPU**: suggest 30 fps.

### 3. Set up the project

- **Full music video:** follow `references/stack.md` §1 — copy `assets/starter` to PROJECT (prefer a short path like `~/videos/<song>` — Windows breaks on very deep folders), copy the audio to `public/`, set title/artist/aspect/fps/accent in `src/config.ts`, `npm install`.
- **Quick visualizer:**

```bash
mkdir -p PROJECT/src
cp SKILL/templates/package.json.template PROJECT/package.json
cp SKILL/templates/remotion.config.ts PROJECT/remotion.config.ts
cp SKILL/templates/tsconfig.json.template PROJECT/tsconfig.json
cp SKILL/templates/index.ts.template PROJECT/src/index.ts
cp SKILL/templates/Root.tsx.template PROJECT/src/Root.tsx
cp SKILL/templates/lyricsData.ts.template PROJECT/src/lyricsData.ts
cp SKILL/templates/Composition.tsx.template PROJECT/src/Composition.tsx
cd PROJECT && npm install
```

Then fill `src/lyricsData.ts` (cues: `startFrame = (minutes × 60 + seconds) × FPS`), set `durationInFrames` in `src/Root.tsx` to `ceil(duration seconds × fps)`, and `npm run dev` opens Remotion Studio.

Then the song data:

- With the beat-analysis upgrade: convert the lyrics to `lyrics.csv` (`id,section,text,start,end`; you can read LRC/SRT/VTT and write the CSV yourself), copy `assets/analyze.py` into `scripts/` and run it. It writes `src/data/song.json` and `curves.json` and prints an energy map — your score.
- With the word-timing upgrade: copy `assets/words.py` and run it in the background (`src/data/words.json`; ~10 min on CPU).
- Without upgrades: write `src/data/song.json` yourself from the lyrics file (shape in `references/stack.md` §2) and use `useLevels()` for audio reactivity. For the quick path, write frame-based cues in `src/lyricsData.ts` instead.

### 4. Sonic & lyric map

Before any creative decisions, establish the numbers:

- **FPS:** 60 on a GPU (starter default; 30 without one, 24 for vintage film). The 90s MTV archetype is happiest at 30 fps — it reads as video of its era.
- **BPM → frames:** `framesPerBeat = (60 / BPM) × FPS`. At 92 BPM / 30 fps a beat is ~19.56 frames. Every cut, slam and flash derives from this clock (`references/audio-reactivity.md`).
- **Aspect ratio:** `16:9` (1920×1080) modern widescreen / YouTube; `4:3` (960×720) 90s MTV / CRT retro; `9:16` (1080×1920) TikTok / Reels / Shorts. The chosen archetype may dictate this (creative-direction.md).
- **Structure the song:** map timestamps into `intro`, `verse`, `pre-chorus`, `chorus/drop`, `bridge`, `breakdown`, `outro`. Mark:
  - **downbeats** (kick on 1) → impact slams, scene cuts;
  - **backbeats** (snare on 2 & 4) → camera pulse, 15%-opacity white flashes, contrast flips;
  - **chorus transitions** → palette inversions, typography scale jumps of 25–40%, secondary ad-lib layers.

### 5. Creative direction

- **Aesthetic:** read `references/creative-direction.md`. Pick ONE of the five archetypes (or one intentional blend) for the song's genre — its palette, fonts, aspect ratio and signature elements all follow from it.
- **Story:** read `references/concept.md` — the story and its turn, the color script, the motif, the type system, a role per section, one visual idea per lyric line.
- Write `PROJECT/DIRECTION.md` from `references/direction-template.md`; it's the contract every scene follows. Tell the user the concept in 5–8 lines and keep going, unless they asked to approve it first.

### 6. Timeline

List the scenes in `src/Video.tsx` (`<Scene name from to>`), one per verse line, a reusable multi-block component for choruses (`variant` prop), dedicated scenes for hooks, drops, bridge, breakdown, intro and outro. Put cuts on a beat just before each scene's first sung word (`references/stack.md` §6 has the snippet). Stub unbuilt scenes with `<Placeholder>` so the whole video plays from the start (`npm run dev`).

### 7. Architecture

Every video is four layers, bottom to top:

1. **Reactive canvas** — beat-thumping backdrop, rotating vinyl, halftone, generative gradients, 3D worlds (Three.js in the starter).
2. **Kinetic focal** — spring-driven typography: slams, staggers, ad-lib badges (`references/kinetic-typography.md`).
3. **UI & lower-thirds** — MTV chyron, VU meters, cassette reels, progress HUD, timecodes.
4. **Post-processing** — CRT scanlines, grain, vignette, chromatic aberration, glitch bars (`references/visual-effects.md`).

Core Remotion rules:

- **Everything is a function of `useCurrentFrame()`.** No CSS `transition`, no `setInterval`, no CSS keyframes, no `Math.random`/`Date` — determinism rules in `references/stack.md` §7.
- **`spring()` for impact** — e.g. `{ mass: 0.6, damping: 11, stiffness: 160 }` for slams.
- **`interpolate()` clamped** for fades and holds.
- **Rhythmic pulse:** `beatProgress = (frame % framesPerBeat) / framesPerBeat`; `kickThump = Math.exp(-beatProgress * 4.5)` — instant punch, exponential decay.

### 8. Build the scenes

`references/stack.md` has the API; `references/production.md` has the build split.

- **Plates first** (only if image generation is on): generate all photo plates before scene work — image model and Remotion's WebGL share the GPU and slow each other to a crawl (production.md §1).
- **With subagents:** 4–6 parallel workers by section (production.md §2–3). Each gets DIRECTION.md, stack.md, the matching example files, the files it owns, and the verify loop.
- **Without subagents:** build in order of impact: first 15 seconds, chorus, drops, then the rest (production.md §4).

### 9. Review like a director

Stills and contact sheets of every scene, both sides of every cut, and a run of consecutive frames around a beat. `references/production.md` §5 has the checklist. Fix, re-check what changed, keep `npx tsc -p .` clean.

### 10. Render, export, hand off

Time a 4-second sample for an honest ETA, render the master in the background, then encode per platform with the commands in `references/platforms.md` (always make a ≤ 2:20 cut for X). Verify each file (duration, size, decodes end to end), deliver it, say what you checked and what you didn't. Delete your stills and samples.

## Pitfalls from the reference build

- **Windows long paths:** in very deep folders Remotion's Chrome/ffmpeg fail with `spawn … ENOENT` even though the files exist. Use a short project path, or the config fix in `references/stack.md` §9.
- **GPU contention:** never generate images while rendering.
- **Flicker = non-determinism:** no `Math.random`, `Date`, timers, CSS animations, or R3F `useFrame`; everything derives from time.
- **Parallel workers** each write stills to their own folder; nobody runs `rm out/*`.
- **Heavy CSS blur** on big layers every frame kills render speed.
- **Archetype discipline:** one archetype owns the type and palette. A second may contribute one element (glitch bars inside a CRT frame) — never blend all five.
