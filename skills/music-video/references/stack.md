# Remotion build contract

Load when creating or changing the project. Read the copied files and their callers before using a helper; the historical examples are not the API authority. The foundations provide timing and rendering infrastructure, not a finished direction.

## 1. Choose a foundation

### Full scene-based project

Copy `assets/starter/` into a new project directory, preserving its package/config files. Create `public/` if needed and copy the source recording there without changing its actual format or extension. A short project path can avoid tooling/path problems.

```bash
cp -R SKILL/assets/starter PROJECT
mkdir -p PROJECT/public
cp "SOURCE_AUDIO" PROJECT/public/track.wav
cd PROJECT
npm install
```

Replace the path tokens and destination extension appropriately; do not overwrite the user's source. Use equivalent file operations on platforms without these commands. Install only in the output project and with authorization appropriate to the environment.

The main component is named `Video`, entry is `src/index.ts`, and composition ID is `Video`. In `src/config.ts`, set `AUDIO` to the real public-relative filename, `ASPECT` to the chosen dimensions, and `FPS` to the chosen rate. Default direction is 16:9 at 30 fps when unspecified. Inspect the actual supported aspect map before adding a new ratio.

`WIDTH`, `HEIGHT`, `SAFE`, `color`, and `font` support scene code. Their initial values are conveniences, not a mandatory palette, crop rule, or font system. Metadata fields are optional helper inputs, not required intake. Keep `HUD` disabled and do not mount `Grade` by default; enable such helpers only when their visible output is justified by the brief.

The full-route data lives in `src/data/song.json`, `curves.json`, and `words.json`. Author actual song data before replacing the development placeholder in `src/Video.tsx` with the shot timeline.

### Quick focused project

Copy the template files into a new project, dropping `.template` where present:

```bash
mkdir -p PROJECT/src PROJECT/public
cp SKILL/templates/package.json.template PROJECT/package.json
cp SKILL/templates/remotion.config.ts PROJECT/remotion.config.ts
cp SKILL/templates/tsconfig.json.template PROJECT/tsconfig.json
cp SKILL/templates/index.ts.template PROJECT/src/index.ts
cp SKILL/templates/Root.tsx.template PROJECT/src/Root.tsx
cp SKILL/templates/lyricsData.ts.template PROJECT/src/lyricsData.ts
cp SKILL/templates/Composition.tsx.template PROJECT/src/Composition.tsx
cp SKILL/templates/Background.tsx.template PROJECT/src/Background.tsx
cd PROJECT
npm install
```

Its composition ID is `MusicVideo`, entry is `src/index.ts`. `src/lyricsData.ts` exports `video` with `fps`, `width`, `height`, `audioFile`, and `previewDurationInSeconds`, plus `lyrics: LyricCue[]`. Defaults are 30 fps, 1920×1080, and empty lyrics. `audioFile: null` is a silent scaffold preview, not a finished video. Assign a real public-relative filename before delivery. Optional beat settings are only for a known tempo/offset; inspect the actual exported shape rather than inventing fields.

The quick root calculates duration from the real source when assigned; the composition plays that file once. Preview duration is only for the null-audio scaffold. Do not replace source duration with the last cue.

A quick `LyricCue` may include `visual: { action, atFrame, intensity }`. `action` is `gather`, `burst`, `orbit`, or `rush`; `atFrame` is an absolute integer inside that cue's half-open frame interval; `intensity` is finite from 0 to 1. Author these mappings from the phrase's meaning, not a keyword classifier. Lines without a new event continue the established world. The root rejects a real-audio lyric export if all cues are unmapped, while `lyrics: []` remains valid for a visual-only film.

`Background.tsx` supplies the explicitly named space/gold-dust/disco reference treatment and shared event evaluation. Composition passes the same event state to the environment and focal type, preserving the result across gaps and the tail. See [lyrics drive the world](lyric-worlds.md) for the event map, geometry-change diagnostic, and creative acceptance gates. Adapt the material and choreography to the actual song; neither the default look nor passing cue validation makes the video finished.

### Versions and commands

Keep every `remotion`/`@remotion/*` dependency pinned to exactly `4.0.539`; React and React DOM stay at `19.3.1`. The full starter also pins Three.js, React Three Fiber, GSAP, fonts, and TypeScript in its manifest. Do not gratuitously upgrade or infer compatibility from a historical snippet. Read the installed version's API and CLI help when needed.

`npm run dev` opens Studio; `npx tsc -p .` checks types. Run interactive preview only in a properly managed background process, not a blocking agent command. No GPU or optional Python dependency is required simply to use the foundations.

## 2. Source data and duration

Probe the actual recording with an available supported tool. With a system probe:

```bash
ffprobe -v error -show_entries format=duration -of json public/track.wav
```

The full starter consumes `song.json` for duration and cues. Write this file authoritatively from the source, even without analysis. Its fields are:

- `fps`: sampling rate for the precomputed analysis curves, not necessarily composition fps.
- `duration`: measured source duration in seconds, including the entire tail.
- `bpm`: verified/estimated positive tempo, or `0` for unknown.
- `beats`, `downbeats`, `kicks`: source-second timestamps; empty arrays when unavailable. A synthetic tempo grid is not a detected instrument list.
- `lyrics`: verified entries with `id`, `section`, `text`, `start`, `end`, or `[]` for a non-lyric film. Times are source seconds.

Do not leave the shipped preview duration in a real project. Validate finite positive duration, cue ordering/ranges, and actual asset existence. If `analyze.py` is used, inspect and reconcile its output with the independent duration probe and trusted authored data; see `upgrades.md` for its limitations.

`curves.json` contains sampled analysis channels such as `low`, `mid`, `high`, `rms`, `onset`, and `energy`. The `song.fps` value describes their timebase. Composition fps may differ without changing the source-time mapping. Zero curves mean no measured variation, not a quiet recording.

`words.json` maps line IDs to `{ w, start, end }` arrays. Empty word data triggers the starter's approximate within-line spreading. Do not describe that fallback as checked alignment. No lyric file is required for a visual-only film.

Remotion's [`calculateMetadata`](https://www.remotion.dev/docs/calculate-metadata) resolves composition metadata before rendering; it is not a duration fix that runs after export. The quick root uses metadata calculation for assigned audio. For the full route, ensure its root duration calculation and authoritative `song.json` agree with the source; inspect the actual root before changing it.

[`getAudioDurationInSeconds`](https://www.remotion.dev/docs/get-audio-duration-in-seconds) remains supported in Remotion 4.x, though deprecated in favor of newer metadata APIs. Its use in the pinned foundation is not a missing-API error. Do not introduce a dependency upgrade solely to replace it.

Use `Math.ceil(duration * fps)` for composition duration, preserving the final partial frame. Play source audio exactly once at the root of the intended audio timeline. Scene components must not each mount the whole recording.

## 3. Time and available helpers

Read `src/lib/clock.tsx`, `song.ts`, `levels.ts`, and the caller before relying on them.

- `Clock` provides global song seconds; mount it above the shot sequences.
- `Scene` accepts `name`, `from`, `to` in global seconds. It rounds shared boundaries into a half-open frame range.
- `useTime()` returns global seconds. `useScene()` returns global `t` and scene `from`, `to`, `local`, `duration`, `progress`.
- `useTimeline(build, time)` seeks a paused GSAP timeline. Pass absolute scene-local time for shot choreography; do not let it free-run or give React and GSAP competing ownership of the same property.
- `line(id)`/`lines` expose verified lyric entries and their supplied or approximate word timing. Use only when lyrics are part of the direction.
- `beatAt`, `barAt`, `pulse`, `barPulse`, `nearestBeat`, `beatsBetween`, `cutBefore` operate on the available grids. Empty grids remain inactive. `BEAT` and `BPM` are not evidence of actual drums; do not divide by an unknown tempo.
- `curve(name, t)` samples precomputed curves in source seconds. `useLevels()` derives coarse audio bands for the global source position. Neither is a semantic event classifier.
- `tween`, `progress`, `envelope`, `mix`, `clamp`, `rand`, `noise`, and `ease` in `lib/motion.ts` are optional deterministic construction tools.

`useCurrentFrame()` inside a `Sequence` is local. It is appropriate for an entrance but not directly for `visualizeAudio` of the whole recording. That API returns `number[]`; see `audio-reactivity.md` for the source-frame contract, beat offsets, fractional periods, and cue quantization.

## 4. Scenes and components

Construct shots around the phrase/section plan, not one file per lyric. A shot can be a fixed composition, a multi-event continuous move, or a reusable visual family with explicit states. A repeated chorus component is an implementation option, not permission to replay a generic loop.

Useful full-route components, when needed:

- `Lyric` and `useWords(id)` for lyric layouts; inspect their actual props.
- `Plate` for an existing `public/plates/<name>.png`; its default movement is not a camera rule.
- `Stage3D` for a Three.js shot; favor a single canvas and instancing within a shot.
- `Grade` and `Hud` as opt-in historical helpers, not required global layers.
- `Placeholder` for development only; replace before delivery.

Build the timeline in `src/Video.tsx` with adjacent `Scene` boundaries. Choose boundaries from the authored edit. Do not snap everything with `cutBefore()` by default. Use one rounded frame for both sides of a cut; reject zero-length spans and check for gaps/overlaps. Keep local choreography separate from global analysis.

## 5. Deterministic rendering

Remotion can seek or render frames out of order. Every animated value must be reproducible from the requested frame and explicit data.

No wall-clock time, unseeded randomness, live playback state, free-running timers, CSS animation/transition clocks, R3F `useFrame` loops, or simulation state advanced from previously rendered frames. Use seeded randomness, sampled curves, and absolute frame/time evaluation. For physics, precompute states or use a deterministic evaluation supported by the renderer.

Use Remotion media components as appropriate, load/await fonts and assets, and verify direct seeking before delivery. A source search for forbidden clocks is helpful but is not proof of determinism; compare a representative direct-seek frame across repeated renders when behavior is in doubt. Stable output can still jitter unpleasantly; inspect motion.

## 6. Review and render commands

Use the correct composition ID for the selected route. These examples are for the full project:

```bash
npx tsc -p .
npx remotion compositions src/index.ts
npx remotion still src/index.ts Video out/review/frame-120.png --frame=120
npx remotion render src/index.ts Video out/review/proof.mp4 --frames=120-239
npx remotion render src/index.ts Video out/master.mp4
```

For the quick route, substitute `MusicVideo` for `Video`. CLI frame ranges use inclusive endpoints; a half-open shot `[120, 240)` is reviewed with `--frames=120-239`. Calculate ranges from the actual fps and composition length, not copied timestamps. Do not request nonexistent frames in a short preview.

Inspect images with an image viewer and clips with audiovisual playback where available. Check frames around every cut, not only settled animation states. A contact sheet is optional; use system FFmpeg only when its installed filters support the operation. Separate stills are a valid alternative, not a replacement for motion review.

For a system FFmpeg/probe installation:

```bash
ffprobe -v error -show_entries format=duration,size:stream=index,codec_type,codec_name,width,height,avg_frame_rate,pix_fmt,color_range -of json out/master.mp4
ffmpeg -v error -i out/master.mp4 -f null -
```

If using Remotion's bundled tooling, inspect the installed CLI's supported commands, codecs, and filters instead of assuming system parity. A full decode checks integrity; watch the actual encoded output with sound to judge edit and sync. See `production.md` for creative and technical gates, and `platforms.md` only when making delivery variants.

Measure a representative render before estimating duration. Use separate review output folders for concurrent work. Run long renders through a managed background process appropriate to the host, preserve logs, and report failures honestly. Remove only disposable review files you created.

## 7. Environment failures

Check the actual error before changing the stack: missing source files, unavailable browser downloads, unsupported filters, path length, memory pressure, and renderer configuration can look similar. A shorter output path may help on Windows, but `ENOENT` is not proof of a path-length failure. Consult the installed renderer's configuration and [browser setup](https://www.remotion.dev/docs/renderer/ensure-browser) before introducing platform-specific binary paths. Do not force a GPU backend or copy compositor binaries as a default setup step.
