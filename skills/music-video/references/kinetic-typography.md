# Kinetic typography techniques

Typography is the protagonist of a lyric video. These techniques give text emotional weight and rhythmic punch.

## 1. The 3D street extrusion (retro hip-hop & pop)

The iconic 90s/2000s layered-sticker depth, built from stacked CSS `text-shadow`:

```tsx
export const get3DShadow = (strokeColor: string, shadowColor: string) =>
  [
    `3px 3px 0 ${strokeColor}`,
    `-3px -3px 0 ${strokeColor}`,
    `3px -3px 0 ${strokeColor}`,
    `-3px 3px 0 ${strokeColor}`,
    `5px 5px 0 ${shadowColor}`,
    `6px 6px 0 ${shadowColor}`,
    `7px 7px 0 ${shadowColor}`,
    "9px 9px 12px rgba(0,0,0,0.85)",
  ].join(", ");
```

Pair it with a heavy block face (`Impact`, `Arial Black`) and an accent stroke color.

## 2. Rhythmic word staggering

Don't show the whole line at once — stagger words onto the screen so the audience feels the singer's or rapper's cadence:

```tsx
const words = activeLyric.text.split(" ");

{words.map((word, index) => {
  const wordDelay = index * 2; // 2 frames per word
  const wordSpring = spring({
    frame: Math.max(0, localFrame - wordDelay),
    fps,
    config: { damping: 10, mass: 0.5, stiffness: 200 },
  });

  return (
    <span
      key={index}
      style={{
        display: "inline-block",
        transform: `scale(${wordSpring})`,
        margin: "0 8px",
      }}
    >
      {word}
    </span>
  );
})}
```

## 3. Motion archetypes by lyric role

| Lyric type | Animation | Spring config | Visual treatment |
|---|---|---|---|
| **Punchline / slam** | scale 2.5 → 1.0 | `{ damping: 9, stiffness: 220 }` | Giant block type, shaking shadow |
| **Melodic flow** | slide X: -80 → 0 | `{ damping: 14, stiffness: 100 }` | Italicized, letter-spaced, tracking out |
| **Ad-lib / backing** | angled pop -5° → 0° | `{ damping: 8, stiffness: 250 }` | Tape badge, neon color, graffiti script |
| **Chorus anthem** | radial bloom + glow | `{ damping: 12, stiffness: 140 }` | Vibrant primary color, bold borders |
| **Breakdown / outro** | slow drift + blur fade | linear interpolation | Monospace / distressed stencil |

The quick-path composition (`templates/Composition.tsx.template`) implements all five as a `motion` dispatch on `LyricCue` — `slam`, `slide`, `pop`, `stagger`, `float`.

## 4. Width-axis pumping (variable fonts)

The starter's Archivo Variable carries a width axis (62–125). Pumping width with the beat — `fontStretch: ${62 + kickThump * 60}%` — makes type breathe with the music. Condensed (62) at weight 900 stacks beautifully in vertical frames.

## 5. Rules that keep it readable

- Words appear exactly when sung; entrances 0.12–0.45 s. Unsung words hidden or ghosted at ≤ 0.15 opacity.
- Big enough to read on a phone at arm's length, inside the safe band (`SAFE` in `src/config.ts`).
- Max two type styles in one moment.
- Exits with intent (blur, scale-down, cut) — or let the cut replace them.
