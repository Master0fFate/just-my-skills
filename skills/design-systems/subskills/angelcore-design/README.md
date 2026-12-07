# angelcore-design / v6.3.0

A reusable skill for the user's angelcore look: a hard-edged near-black
interface with whitewashed light. The frame is square, mono, thin-ruled, and
uncaged. The art is blown to white, haloed, grained, scratched, and dissolved
into the void, with thin ornaments and a tracked serif voice. Interface-first;
it also covers websites, hero and cover pages, CLI output, real terminal
interfaces, and explicitly requested non-UI work.

## Start here

Install the complete `design-systems` folder in the location where your agent
loads local skills. Its wrapper routes to this nested skill; keep this folder's
relative paths intact. Remove an older standalone `angelcore-design` install to
avoid duplicate discovery. The exact installation path depends on your agent.

Give the agent a real task and the content it must use. For example:

> Use angelcore-design in reference-monochrome mode. Build the requested settings
> panel in the existing stack. Start without an image. Keep square corners,
> compact mono type, thin separators, and visible keyboard focus. Implement the
> input, selected, disabled, empty, and error states that apply. Render it at
> normal size and check the narrow layout before delivery.

More task-specific starters are in `references/prompt-recipes.md`.

`SKILL.md` is also usable alone. It contains the core rules, tokens, image method,
and release gate. The full folder is the preferred version because it includes
the reference, helper code, and state contracts.

## What is included

| Path | Use |
| --- | --- |
| `SKILL.md` | Core rules and required build loop. |
| `references/look.md` | The designer's read of the four cover references: ten properties, iconography, measured signature, per-cover notes. |
| `references/look/` | User-supplied cover references. Local only and git-ignored, because the covers are other people's artwork. Never product assets. |
| `references/reference-audit.md` | What the supplied files support, gaps in v4, and limits. |
| `references/target-ui.png` | Capture of the Fate UI Angelcore skin. Visual reference only. Never use it as a product background. |
| `references/tokens.json` | Neutral palette, geometry, type, and spacing values. |
| `references/visual-system.md` | Relationships that carry the style across layouts. |
| `references/no-cages.md` | Hard ban on 4-sided mid-gray field/button cages and native white bevels. |
| `references/components.md` | Component anatomy and state contracts. |
| `references/image-treatment.md` | Whitewash, binary, ambient, and ASCII workflows. |
| `references/quality-check.md` | Hard failures, visual review, and test reporting. |
| `references/sources.md` | Primary sources and source-use limits. |
| `assets/angelcore.css` | Scoped, reusable CSS primitives, including the serif voice classes. |
| `assets/angelcore-art.css` | The light layer: stage, fade, grain, scanlines, halo, ornaments, cold tint. |
| `assets/ornaments.svg` | Sparkle, cross, sigil, filigree, chain, and scratch symbols. |
| `assets/grain.png` | Seeded transparent grain tile for the stage. |
| `tools/whitewash.py` | Seeded light pipeline: crush, halation, grain, scratches, fade, band dither, tint, grain tile. |
| `tools/ascii_dither.py` | Deterministic dither and ASCII converter with validation. |
| `tools/audit.py` | Package, neutral-token, contrast-pair, and static CSS checks. |
| `examples/web/` | Workspace, ordinary website, component, and release-page examples. |
| `examples/angelify/angelify.html` | A finished single-file showcase: product page and working TUI mock for a sample AI TUI called Angelify. Repository example only; the skill never loads it. |
| `examples/terminal/demo.py` | Plain CLI snapshots and a real small curses TUI. |

Repository-only [development checks](https://github.com/Master0fFate/just-my-skills/tree/main/tests/angelcore-design) and [historical evidence](https://github.com/Master0fFate/just-my-skills/tree/main/docs/angelcore-design/evidence) are not part of the installable skill.

The CSS uses `.ac` as its scope. Add that class to a containing element or the
page body. Use the existing product's layout and framework. Do not copy the
example workspace structure into every new component.

## Open the web examples

The examples have no build step, external font, CDN, or runtime package dependency.
Serve the bundle root so all relative paths work:

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Then open `http://localhost:8000/examples/web/index.html` in a browser. The page
links to the website and component examples. Serving the folder is preferred to
opening files directly. Nothing in these demos sends data to a service.

Workspace: project and file filters, selection, sample-file preview, local notes,
secondary-panel controls, settings, and an idle-only two-ink dither of a profile.
Website: native reading layout, filters, note disclosure, and an email form that
sends nothing.
Components: action feedback, disabled control, form error, select, checkbox,
record selection, a native dialog, a table, and a working empty-state action.
Release: a cover stage with a carved, whitewashed portrait and a washed residue
in the eyes, a tracked serif title with a ghost echo, the tracklist as the voice
list, three ornaments, a cold tint toggle, and a format picker with one primary
action. Every page follows the one-job-per-frame rules in `SKILL.md`.

All notes and settings are memory-only and reset when the page reloads. The
website and component pages use no image. The workspace and release art comes
from images generated locally with Qwen Image 2.1. The synthetic folded-surface
image and its derived samples are renderer test fixtures only.

## Run the terminal example

Plain output works without third-party packages:

```sh
python examples/terminal/demo.py --width 80 --height 24
python examples/terminal/demo.py --view review --width 120 --height 40
python examples/terminal/demo.py --interactive
```

Interactive mode needs a TTY and Python's `curses` module. Use j/k or arrow keys
to select, Tab to change view, and q or Escape to exit. Resize redraws the view.
The example has no filesystem access. The display uses an explicit ASCII escape
fallback for unsupported or non-ASCII labels; it does not change the original
input string. Plain output never emits terminal control sequences.

On hosts without `curses`, use the plain snapshots. Windows, macOS, and different
terminal emulators were not tested in this build. See the [historical test report](https://github.com/Master0fFate/just-my-skills/blob/main/docs/angelcore-design/evidence/test-report.md).

## Convert an image

```sh
python -m pip install -r requirements.txt
python tools/whitewash.py source.png hero.png --seed 3 --sparkles 5 --scan-period 3 --report hero.json
python tools/whitewash.py source.png ambient.png --seed 3 --peak 0.3 --halo 0.4 --scratches 3 --grain 0.03
python tools/ascii_dither.py source.png output.png --width 512 --scale 2
python tools/ascii_dither.py source.png output.txt --mode ascii --width 80
```

The whitewash report prints three signature numbers. Compare them to the
targets in `references/look.md`.

Read `references/image-treatment.md` before using ambient gray inks or custom
glyph coverage. The tool's binary output is not the same as a complete 1-bit
browser screenshot. The default ASCII coverage values are estimates.

## Run the checks

For the installed skill, run `python tools/audit.py` from the skill folder.
For development checks, run these commands from the full repository root:

```sh
python -m pip install -r tests/angelcore-design/requirements.txt
python -m pytest -q tests/angelcore-design
python skills/design-systems/subskills/angelcore-design/tools/audit.py --output .cache/angelcore-design/package-audit.json
python -m playwright install chromium
python tests/angelcore-design/browser_check.py
```

When local HTTP navigation is unavailable, run
`python tests/angelcore-design/browser_check.py --offline` instead. The browser
script uses system Chromium when available, otherwise the installed Playwright
browser. HTTP mode starts a loopback-only server; offline mode starts no server
and inlines the same trusted local HTML, CSS, JavaScript, and images. Offline
mode does not test HTTP asset loading. Chromium sandboxing is enabled by default.
Use `--no-sandbox` only in an approved isolated local-test environment, never to
browse untrusted sites. Output defaults to `.cache/angelcore-design` at the
repository root; `--output <directory>` overrides it.

The checks are deliberately separate: local code tests, browser behavior and
layout checks, and visual inspection. None alone proves user preference or full
accessibility conformance. The [historical test report](https://github.com/Master0fFate/just-my-skills/blob/main/docs/angelcore-design/evidence/test-report.md)
does not verify a new revision. Record fresh results rather than reusing earlier
pass counts.

## Rights and reuse

No font files are included. No external photo is included. The user-provided
screenshot remains reference material; no public redistribution rights over its
branding, project names, or underlying artwork are asserted. Remove that file
before publishing the bundle unless you have the needed rights. The default
package audit permits this omission; use `--require-reference` for a private
reference-complete bundle. Without that image, supply an authorized reference
or apply the written system and disclose the visual-evidence limit. The new
example source image is a clearly labeled numerical test fixture.

The four cover references in `references/look/` are not in the public
repository. They are listed in `.gitignore` and stay on the machine that
received them. `references/look.md` holds the written read, which is enough
to apply the look without the images.

`examples/angelify/angelify.html` embeds two images generated locally with
Qwen Image 2.1 and processed with `tools/whitewash.py`. The web examples'
`idle-profile.png` and `release-halo-*.webp` come from the same local model. No artist or work was
named in the prompts. The model is under the Qwen Research License; check it
before commercial use. The page loads two Google Fonts from their CDN and
bundles no font files.
