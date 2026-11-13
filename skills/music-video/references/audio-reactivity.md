# Invisible synchronization

Load when a shot needs rhythmic or spectral behavior. Timing is machinery, not on-screen content. Beat markers, meters, timecodes, and waveform graphics are not required to prove synchronization.

## Choose the right evidence

A manually checked cue can be stronger than an automatic grid. Use phrase boundaries, a held note, an actual transient, an arrangement change, or silence where that serves the shot. Constant pulsing is not the goal.

BPM gives a periodic tempo hypothesis. It does not identify actual kicks, snares, meter, or the first downbeat. A low-frequency peak is not necessarily a kick. Automatic beat and downbeat candidates require listening/review, especially with pickups, tempo changes, swing, rubato, or sparse drums. Do not call beats 2 and 4 “detected snares.”

Unknown BPM means no fabricated rhythm. Leave beat/downbeat arrays empty and set the full-route schema's `bpm` to `0`. Use checked cues, slow phrase choreography, or bounded audio-derived values instead. Quick-route optional beat settings may be absent. Do not substitute a plausible genre tempo.

## Global source time versus local scene time

`useCurrentFrame()` inside a `Sequence` is local to that sequence. Using it directly to sample the recording restarts analysis at each cut. The starter's `Clock` above the scenes provides global seconds through `useTime()`; `useScene()` also provides local seconds for choreography.

Use global source time for lyrics, beat candidates, and audio analysis. Use local time for a shot's entrance or reveal. If the recording starts at composition frame zero and is neither trimmed nor sped up, `sourceFrame = Math.round(globalSeconds * fps)`. If you deliberately edit the source, map composition time to source time explicitly and use the same mapping for playback and analysis.

Nested sequences do not change the recording's origin. Test a late-song scene by seeking directly into it; the value must correspond to that part of the file, not its opening.

## A tempo clock without drift

Keep the beat period fractional. At 92 BPM and 30 fps it is about 19.565 frames; rounding the period to 20 creates cumulative drift. Specify the offset in source seconds, and round individual event timestamps only when assigning frames.

```ts
export const beatSignal = (
  sourceFrame: number,
  fps: number,
  bpm: number | null,
  offsetSeconds: number,
) => {
  if (bpm === null || !Number.isFinite(bpm) || bpm <= 0) {
    return { index: -1, phase: 0, pulse: 0 };
  }
  const elapsed = sourceFrame / fps - offsetSeconds;
  if (elapsed < 0) return { index: -1, phase: 0, pulse: 0 };
  const total = elapsed * bpm / 60;
  const index = Math.floor(total);
  const phase = total - index;
  return { index, phase, pulse: Math.exp(-phase * 6) };
};
```

This is a synthetic tempo pulse, not a kick detector. Its offset does not prove the bar phase. Specify a meter and a separately checked first downbeat only if the shot actually needs bars. For changing tempo, use reviewed event timestamps instead of extending a fixed clock across the whole recording.

The full starter supplies `beatAt`, `barAt`, `pulse`, `barPulse`, and beat queries in `src/lib/song.ts`. Empty grids must remain inactive. `cutBefore()` is a convenience, not a direction rule: use it only when snapping improves the intended cut.

## Audio data and the correct API

[`useAudioData`](https://www.remotion.dev/docs/use-audio-data) loads analysis data for a source. [`visualizeAudio`](https://www.remotion.dev/docs/visualize-audio) returns a `number[]`, not an object with `samples[i].value`:

```ts
const spectrum = visualizeAudio({
  audioData,
  fps,
  frame: globalSourceFrame,
  numberOfSamples: 64,
});
const firstBin = spectrum[0] ?? 0;
```

Call this only after `audioData` has loaded. `globalSourceFrame` must address the actual recording. FFT samples are analysis values over a window, not exact semantic events or a guaranteed isolated instrument signal. The starter's `useLevels()` provides coarse `low`, `mid`, and `high` bands; inspect its normalization before treating those values as physical measurements.

Map a signal to one controlled property with a bounded range. For example, a reflective surface can become slightly rougher through a dense passage while the camera remains fixed. A light source can respond in a small part of the image without flashing the entire frame. Establish a designed baseline so silence still produces a composed image.

For smoothing, sample a deterministic neighborhood of source data or precompute curves. Do not accumulate levels from the previous rendered frame: Remotion can render out of order. Never use live audio playback events, wall-clock timers, or mutable simulation history as the animation clock.

## Cue quantization

Keep authoritative cue timestamps in source seconds where available. Convert each shared boundary once with `Math.round(seconds * fps)`. Treat a cue as `[startFrame, endFrame)`: visible when `frame >= startFrame && frame < endFrame`. Consecutive shots must reuse the same rounded boundary. Reject collapsed or negative spans rather than hiding them with arbitrary extra frames.

Composition duration is different: use `Math.ceil(sourceDuration * fps)` so the final partial frame and complete audio tail are retained. Do not derive duration from the final lyric or beat. Uniform delays and syllable-weighted word spreads are approximate design timing unless checked against aligned vocals; see `kinetic-typography.md`.
