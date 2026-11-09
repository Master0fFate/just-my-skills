# Creative direction & aesthetic archetypes

Avoid generic, white-text-on-black-box lyric videos. Every music video must project an authentic artistic identity matched to the song's genre.

Pick ONE archetype — or one intentional blend: the chosen archetype owns the type and palette; a second may contribute a single element (glitch bars inside a CRT frame). Never blend all five.

## Aesthetic archetype matrix

### 1. 90s Golden Era / Boom-Bap & G-Funk

- **Vibe:** Yo! MTV Raps, Spike Jonze, West Coast / East Coast classics.
- **Aspect ratio:** `4:3` (960×720 or 1440×1080). 30 fps reads as video of the era.
- **Fonts:** `Impact`, `Arial Black`, `Haettenschweiler`, `Bebas Neue`.
- **Palette:**
  - Base: asphalt `#0D0B10`, record vinyl `#161616`.
  - Accents: street-lamp amber `#FFB703`, cherry fire `#E63946`, G-funk gold `#FFD700`.
- **Signatures:**
  - Lower-third MTV chyron card sliding in at start and outro (visual-effects.md §3).
  - Phosphor scanlines and curved CRT tube bezel (visual-effects.md §1).
  - Analog stereo VU meter ladders bouncing to the drum beat (visual-effects.md §4).
  - Spinning 12" vinyl with a custom center label.
  - 3D street-extrusion type shadows (kinetic-typography.md §1).

### 2. Swiss Kinetic / Brutalist Editorial

- **Vibe:** high-concept electronic, techno, minimalist rap, UK drill.
- **Aspect ratio:** `16:9` (1920×1080).
- **Fonts:** `Neue Haas Grotesk`, `Syne Extra Bold`, `Druk Wide`, `Space Grotesk`.
- **Palette:**
  - Base: pitch black `#000000`, bright canvas `#FFFFFF`.
  - Accent: safety orange `#FF4800` or acid volt `#D4FF00`.
- **Signatures:**
  - Giant typographic blocks bleeding off the frame edges.
  - Continuous animated tick-tape borders and frame coordinates (`REC 00:42:18`).
  - Strict modular geometry: split-screen columns that swap colors on the snare hit.
  - Tight tracking, one accent, zero gradients.

### 3. Neo-Tokyo / Cyberpunk Trap

- **Vibe:** synthwave, hyperpop, phonk, dark trap.
- **Aspect ratio:** `16:9` or `9:16`.
- **Fonts:** `Orbitron`, `JetBrains Mono`, `Chakra Petch`.
- **Palette:**
  - Base: void navy `#04040C`.
  - Neon: laser cyan `#00F0FF`, magenta glow `#FF0055`, acid toxic `#39FF14`.
- **Signatures:**
  - Sub-pixel RGB chromatic aberration split (`textShadow: "-2px 0 #00F0FF, 2px 0 #FF0044"`; scale the offset with `kickThump`).
  - Horizontal glitch displacement bars on heavy 808 sub drops (visual-effects.md §2).
  - Hexagonal grids and targeting reticles locking onto individual words.
  - Terminal monospace tags (`JetBrains Mono`), vector wireframes.

### 4. Y2K Fanzine / Xerox Grunge

- **Vibe:** pop punk, midwest emo, 2000s indie sleaze, skate video.
- **Aspect ratio:** `4:3` or `16:9`.
- **Fonts:** distressed typewriter, bold marker, stencil, cut-out sans.
- **Palette:**
  - Base: newsprint gray `#E5E5E5`, dirty charcoal `#1F1F1F`.
  - Accents: highlighter yellow `#FFF700`, cyan `#00E5FF`.
- **Signatures:**
  - Halftone dot screen overlays (`radial-gradient`).
  - Slanted ad-libs styled as taped stickers or spray-paint stencils.
  - Frame-to-frame paper texture jitter (`seed = Math.floor(frame / 2)`).
  - Torn paper edges, photocopier grain, sticker badges.

### 5. Psychedelic Liquid / Dreamwave

- **Vibe:** ambient, dream pop, shoegaze, liquid R&B.
- **Aspect ratio:** `16:9` or `1:1`. 24 fps for film feel.
- **Fonts:** `Archivo` at low weight with a wide width axis, `Instrument Serif` italic for tender words.
- **Palette:**
  - Base: deep plum `#1A0B2E`, midnight teal `#06202A`.
  - Accents: sunrise coral `#FF6B4A`, ultraviolet `#7C4DFF`, sea glass `#00D9C0`, cream `#FFF4E0`.
- **Signatures:**
  - Liquid gradient fields: large radial/conic gradients whose position drifts with `noise(frame * 0.01, seed)`.
  - Chromatic trails behind moving type (3–5 offset copies at 10–15% opacity).
  - Fluid typography: variable-font width axis pumping with the bass (kinetic-typography.md §4).
  - Subtle zoom drift (2–4% over a section) and 16mm film dust (visual-effects.md §5).
  - Slow bloom, dissolves on the downbeat instead of hard cuts.

## Camera motion rules

1. **The kick thump** — on every bass drum hit, apply an instant camera scale pulse:

```tsx
const cameraZoom = 1 + kickThump * 0.035;
```

2. **The snare cut** — on the snare (beats 2 and 4), flip visual contrast, invert accent colors, or flash a 1-frame 15%-opacity white overlay.

3. **The chorus escalation** — increase typography scale by 25–40%, shift background movement from passive rotation to aggressive translation, and activate secondary ad-lib visual layers.
