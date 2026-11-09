# Analog shaders, post-processing & CRT overlays

Clean digital video looks cheap. Subtle CRT, film, or lens artifacts create tactile presence. All components below are pure functions of the frame — safe for parallel rendering.

## 1. CRT scanlines & barrel vignette

```tsx
export const CrtScanlines: React.FC = () => (
  <div
    style={{
      position: "absolute",
      inset: 0,
      pointerEvents: "none",
      zIndex: 90,
      background: "repeating-linear-gradient(0deg, rgba(0,0,0,0.28) 0px, rgba(0,0,0,0.28) 1.5px, transparent 1.5px, transparent 3px)",
      boxShadow: "inset 0 0 90px rgba(0,0,0,0.9)",
      borderRadius: 16,
    }}
  />
);
```

## 2. VHS tracking-bar jitter

Periodic horizontal displacement bars — use on heavy 808 drops (cyberpunk) or for Y2K paper jitter.

```tsx
export const VhsTrackingBar: React.FC<{ frame: number; height?: number }> = ({ frame, height = 1080 }) => {
  const cycle = frame % 120;
  if (cycle > 14) return null; // only show periodically

  const yPos = (cycle / 14) * height;
  return (
    <div
      style={{
        position: "absolute",
        top: yPos,
        left: 0,
        right: 0,
        height: 18,
        backgroundColor: "rgba(255,255,255,0.08)",
        filter: "blur(2px)",
        transform: `skewX(${Math.sin(frame) * 10}deg)`,
        pointerEvents: "none",
        zIndex: 95,
      }}
    />
  );
};
```

## 3. MTV-style chyron lower-third

```tsx
export const MtvChyron: React.FC<{
  frame: number;
  fps: number;
  song: string;
  artist: string;
  album?: string;
  trigger?: [number, number]; // [startFrame, endFrame]
}> = ({ frame, fps, song, artist, album, trigger = [30, 240] }) => {
  const [start, end] = trigger;
  if (frame < start || frame > end) return null;

  const localFrame = frame - start;
  const slideIn = spring({ frame: localFrame, fps, config: { damping: 14 } });
  const slideOut = interpolate(localFrame, [end - start - 20, end - start], [0, -400], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const xPos = interpolate(slideIn, [0, 1], [-400, 32]) + slideOut;

  return (
    <div
      style={{
        position: "absolute",
        bottom: 36,
        left: 0,
        transform: `translateX(${xPos}px)`,
        display: "flex",
        flexDirection: "column",
        gap: 2,
        zIndex: 80,
        fontFamily: "'Helvetica Neue', Arial, sans-serif",
      }}
    >
      <div style={{ background: "#000", color: "#FFF", padding: "4px 12px", fontSize: 16, fontWeight: 900 }}>
        "{song.toUpperCase()}"
      </div>
      <div style={{ background: "#000", color: "#FFE600", padding: "4px 12px", fontSize: 14, fontWeight: 900 }}>
        {artist.toUpperCase()}
      </div>
      {album && (
        <div style={{ background: "rgba(0,0,0,0.85)", color: "#CCC", padding: "3px 10px", fontSize: 11 }}>
          {album}
        </div>
      )}
    </div>
  );
};
```

## 4. Analog VU meter

Needles bounce to the beat. Drive from `kickThump` / `snareSnap` (beat clock) or real audio bands (`useAudioData`). Two needles with different seeds and different drive (R driven by snare) read as stereo.

```tsx
export const VuMeters: React.FC<{ frame: number; kick: number; snare: number }> = ({ frame, kick, snare }) => {
  const needle = (level: number, seed: number) => {
    const wobble = Math.sin(frame * (0.7 + seed * 0.13)) * 0.12;
    const v = Math.min(1, Math.max(0, level + wobble));
    const angle = -34 + v * 68; // -34deg .. +34deg

    return (
      <div style={{ position: "relative", width: 132, height: 72, background: "#0A0A0A", borderRadius: 6, border: "2px solid #2A2A2A", overflow: "hidden" }}>
        <div
          style={{
            position: "absolute",
            left: "50%",
            bottom: 10,
            width: 3,
            height: 56,
            background: "#FFB703",
            transformOrigin: "50% 100%",
            transform: `translateX(-50%) rotate(${angle}deg)`,
          }}
        />
        <div style={{ position: "absolute", left: 0, right: 0, bottom: 4, height: 4, background: "#E63946", opacity: 0.7 }} />
      </div>
    );
  };

  return (
    <div style={{ position: "absolute", bottom: 36, right: 40, display: "flex", gap: 10, zIndex: 80 }}>
      {needle(kick, 1)}
      {needle(snare, 2)}
    </div>
  );
};
```

## 5. 16mm film dust

Frame-deterministic dust — reseed every 2 frames so it shimmers without flickering:

```tsx
export const FilmDust: React.FC<{ frame: number; opacity?: number }> = ({ frame, opacity = 0.18 }) => {
  const seed = Math.floor(frame / 2);
  const spots = Array.from({ length: 14 }, (_, i) => {
    const r1 = Math.abs(Math.sin(seed * 12.9898 + i * 78.233) * 43758.5453) % 1;
    const r2 = Math.abs(Math.sin(seed * 9.871 + i * 311.7) * 26251.353) % 1;
    return { x: r1 * 100, y: r2 * 100, s: 0.8 + r1 * 1.6 };
  });

  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", zIndex: 92, opacity }}>
      {spots.map((p, i) => (
        <div
          key={i}
          style={{
            position: "absolute",
            left: `${p.x}%`,
            top: `${p.y}%`,
            width: p.s,
            height: p.s,
            borderRadius: "50%",
            background: "rgba(255,255,240,0.9)",
          }}
        />
      ))}
    </div>
  );
};
```

For always-on grain and vignette, the starter's `<Grade>` component in the full path already covers it — don't double up.

## 6. Chromatic aberration

Sub-pixel RGB split for cyberpunk / Y2K: `textShadow: "-2px 0 #00F0FF, 2px 0 #FF0044"` on the type layer. Scale the offset with `kickThump` so the split widens on hits.
