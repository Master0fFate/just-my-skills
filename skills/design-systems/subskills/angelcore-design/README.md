# angelcore-design / v6.3.0

Reusable skill for the user's angelcore look: a hard-edged near-black
interface with whitewashed light. Read `SKILL.md` for all rules, tokens,
pipelines, and release gates.

## Install and use

Install the complete `design-systems` folder where your agent loads local
skills; keep relative paths intact and remove any older standalone
`angelcore-design` install. `SKILL.md` also works standalone when helper files
are unavailable. Task-specific prompt starters live in
`references/prompt-recipes.md`.

Scope the CSS by placing `.ac` on the containing element or `body`. Keep the
host product's layout and framework; do not copy the example workspace into
every component.

## Package contents

| Path | Use |
| --- | --- |
| `SKILL.md` | Core rules, tokens, build loop, and release gate. |
| `references/look.md` | Ten properties of the look, iconography, measured signature, per-cover notes. |
| `references/look/` | Local-only, git-ignored cover references (never product assets). |
| `references/target-ui.png` | Fate UI Angelcore skin capture (visual calibration only). |
| `references/reference-audit.md` | What the supplied references support and measurement limits. |
| `references/tokens.json` | Neutral palette, cold tint, geometry, type, spacing, and signature values. |
| `references/visual-system.md` | Structural relationships across layouts. |
| `references/no-cages.md` | Ban on 4-sided mid-gray cages and native desktop bevels. |
| `references/components.md` | Component anatomy and state contracts. |
| `references/image-treatment.md` | Whitewash, binary, ambient, and ASCII workflows. |
| `references/quality-check.md` | Hard failures, visual review rubric, and report format. |
| `references/prompt-recipes.md` | Task-specific prompt starters. |
| `references/sources.md` | Provenance, standards, and source-use limits. |
| `assets/angelcore.css` | Scoped CSS primitives and serif voice classes. |
| `assets/angelcore-art.css` | Light layer: stage, fade, grain, scanlines, halo, ornaments, cold tint. |
| `assets/ornaments.svg` | Sparkle, cross, sigil, filigree, broken halo, chain, and scratch symbols. |
| `assets/grain.png` | Seeded transparent grain tile. |
| `tools/whitewash.py` | Seeded light pipeline and grain tile generator with JSON report. |
| `tools/ascii_dither.py` | Deterministic binary and ASCII converter with JSON report. |
| `tools/audit.py` | Package, token, contrast-pair, and static CSS checks. |
| `examples/web/` | Workspace (`index.html`), website (`archive.html`), controls (`components.html`), and release (`release.html`). |
| `examples/terminal/demo.py` | Pipe-safe CLI snapshots and a small curses TUI. |

Repository-only [development checks](https://github.com/Master0fFate/just-my-skills/tree/main/tests/angelcore-design)
and [historical evidence](https://github.com/Master0fFate/just-my-skills/tree/main/docs/angelcore-design/evidence)
live outside the installable skill.

## Run the examples

Serve the skill root so relative paths resolve (no build step, CDN, or font
download; all form and note state is local and resets on reload):

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Open `http://localhost:8000/examples/web/index.html` to browse all four web
examples.

Terminal example (plain snapshots require only the standard library;
`--interactive` requires a TTY and `curses`):

```sh
python examples/terminal/demo.py --width 80 --height 24
python examples/terminal/demo.py --view review --width 120 --height 40
python examples/terminal/demo.py --interactive
```

## Convert an image

```sh
python -m pip install -r requirements.txt
python tools/whitewash.py source.png hero.png --seed 3 --sparkles 5 --scan-period 3 --report hero.json
python tools/whitewash.py source.png ambient.png --seed 3 --peak 0.3 --halo 0.4 --scratches 3 --grain 0.03
python tools/ascii_dither.py source.png output.png --width 512 --scale 2
python tools/ascii_dither.py source.png output.txt --mode ascii --width 80
```

## Run checks

From the skill folder: `python tools/audit.py` (pass `--require-reference` to
require `references/target-ui.png`).

From the repository root:

```sh
python -m pip install -r tests/angelcore-design/requirements.txt
python -m pytest -q tests/angelcore-design
python skills/design-systems/subskills/angelcore-design/tools/audit.py --output .cache/angelcore-design/package-audit.json
python -m playwright install chromium
python tests/angelcore-design/browser_check.py
```

Use `--offline` when local HTTP navigation is unavailable (inlines local
assets; does not test HTTP loading). Chromium sandboxing stays on by default;
use `--no-sandbox` only in an approved isolated test environment. Output
defaults to `.cache/angelcore-design` (`--output <dir>` overrides it).

## Rights and reuse

No font files or external photos are bundled. `references/target-ui.png` is
visual calibration material outside the repository's MIT license; omit it when
publishing unless you have redistribution rights. `references/look/` is
git-ignored and local-only. Example assets `idle-profile.png` and
`release-halo-*.webp` come from local Qwen Image 2.1 outputs (Qwen Research
License; check terms before commercial use). See `references/sources.md`.
