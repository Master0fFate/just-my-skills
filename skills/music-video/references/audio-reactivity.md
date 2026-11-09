# Audio reactivity & beat-sync math

In Remotion, rhythm is encoded directly into deterministic math — no audio events, no listeners. Every reactive value is a pure function of the frame number, so parallel frame renders stay in sync.

## 1. The beat clock

Given a song's BPM and the composition's frame rate:

```typescript
export const getBeatMetrics = (frame: number, fps: number, bpm: number) => {
  const framesPerBeat = (60 / bpm) * fps;
  const beatTotal = frame / framesPerBeat;
  const currentBar = Math.floor(beatTotal / 4);
  const beatInBar = Math.floor(beatTotal % 4); // 0..3 = beats 1..4
  const beatProgress = (frame % framesPerBeat) / framesPerBeat;

  // Punch curve: sharp rise, exponential decay
  const kickThump = Math.exp(-beatProgress * 4.5);

  // Snare snap: fires on beats 2 and 4
  const isSnareBeat = beatInBar === 1 || beatInBar === 3;
  const snareSnap = isSnareBeat ? Math.exp(-beatProgress * 6.0) : 0;

  return { currentBar, beatInBar, beatProgress, kickThump, snareSnap };
};
```

Mapping to visuals:

| Signal | Use |
|---|---|
| `kickThump` | camera scale pulse `1 + kickThump * 0.035`, VU needles, width-axis pump |
| `snareSnap` | 1-frame white flash at ~15% opacity, contrast flip, accent inversion |
| `beatProgress` | phase for oscillators, shimmer, reticle lock-on |
| `currentBar` | scene logic, palette inversions on bar boundaries |

**Full-path equivalent:** the starter's `src/lib/song.ts` already implements this against an analyzed beat grid — `pulse(t)`, `barPulse(t)`, `beatAt(t)`, `curve(name, t)` (stack.md §3). Use those in full-path projects; the function above is for the quick path and any project without librosa.

**If you have no BPM:** ask the user (producers usually know), or take it from `analyze.py`'s output. Without either, drive motion from Remotion's built-in audio levels (§2).

## 2. Real waveform data (optional)

If the audio file is in `public/`, `@remotion/media-utils` extracts exact per-frame visualization data:

```tsx
import { useAudioData, visualizeAudio } from "@remotion/media-utils";
import { staticFile } from "remotion";

const audioSrc = staticFile("song.mp3");

// Inside a Remotion component:
const audioData = useAudioData(audioSrc);
if (!audioData) return null;

const visualization = visualizeAudio({
  fps,
  frame,
  audioData,
  numberOfSamples: 16, // 16-band EQ visualizer
});
// visualization.samples[i].value is 0..1 per band at this frame
```

The starter wraps this as `useLevels()` → `{ low, mid, high }` for the current frame (stack.md §3).
