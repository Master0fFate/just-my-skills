# Capabilities, not an upgrade questionnaire

Load only when a chosen shot or verification step needs a capability. Start with available tools and build autonomously. Do not interrupt every project with a multi-select installation offer, require an image plugin, or imply a procedural film is an inferior fallback.

## Check the relevant tools

Read the project's manifest/lockfile and the installed CLI's help before assuming compatibility. These foundations pin Remotion packages to `4.0.539` and React/React DOM to `19.3.1`; keep the exact versions aligned. Check the Node requirement of that installed stack rather than copying an old blanket minimum. Official environment guidance: [Remotion setup](https://www.remotion.dev/docs).

Useful read-only probes, only as needed:

```bash
node --version
npm --version
python --version
ffmpeg -version
```

Use `python3` or `py` instead when that is the available interpreter. Probe an optional dependency with that same interpreter:

```bash
python -c "import librosa, numpy; print(librosa.__version__)"
python -c "import torch, transformers; print(torch.__version__, transformers.__version__, torch.cuda.is_available())"
```

A successful import does not prove model availability, enough memory, good singing recognition, or render throughput. Likewise a GPU's presence does not dictate frame rate. Default to 30 fps unless the chosen visual language or destination justifies another rate. Measure the difficult scene before increasing complexity.

## Optional rhythm analysis

If suitable Python packages already exist, `assets/analyze.py` can be copied into the new project's `scripts/` and used to propose tempo, beat/downbeat candidates, band curves, and an energy map. Inspect its inputs and output paths first: it writes the full route's `src/data/song.json` and `curves.json`, replacing existing data there.

```bash
python scripts/analyze.py public/track.wav lyrics.csv
```

The lyric CSV is optional for a visual-only build; a nonexistent file results in no lyric rows. When supplied, its columns are `id,section,text,start,end`; provide valid start/end ranges and verify parser behavior against the actual script. Do not discard a trusted authored timing map merely to regenerate one.

This script estimates beats and uses a four-beat phase heuristic for downbeats. Its low-band onsets are kick candidates, not instrument classification. It does not guarantee exact beats, actual snares, meter, or semantic sections. Review important events, handle empty/uncertain output, and do not extend a tempo hypothesis into unsupported certainty. Preserve the independently verified source duration in the final data.

Without analysis, author `song.json` directly from the recording and available cues. Use no beat grid when unknown. Visual-only phrase choreography does not require an installation.

## Optional word estimates

`assets/words.py` consumes existing timed, verified lyric lines in full-route `song.json`; it is not a prerequisite for a non-lyric video and does not magically turn arbitrary text into checked alignment. It uses a Whisper model through Transformers, matches recognized words, and spreads unmatched runs. Its normalization/matching is language-sensitive and its output needs review, especially for singing, sustained vowels, layered vocals, line starts, and repeated words.

If already provisioned and needed, copy it into `scripts/`, inspect the actual version and model requirements, then run with the recording and language code:

```bash
python scripts/words.py public/track.wav en
```

It writes `src/data/words.json`. Check fallback reports and important word cues; do not call those timings exact. Without alignment, use approximate line/word timing honestly, select fewer typographic events, or make a visual-only treatment. Model download size and runtime depend on the environment; do not promise fixed figures.

## Media and review tools

Use authorized local footage, images, or an existing generation tool when the concept benefits. No specific plugin, external service, or model installation is required. If generation is unavailable, redesign the mechanism using achievable materials rather than making setup homework. Generated assets still need quality and rights review.

A system FFmpeg can help with contact sheets, decoding, and derivatives. Inspect available filters/codecs before prescribing a command; do not assume the bundled build has the same features. Without contact-sheet support, inspect separate Remotion stills and playable clips. Browser/download requirements also depend on the renderer's installed configuration; check [browser setup](https://www.remotion.dev/docs/renderer/ensure-browser).

## Permission and fallback

Ask before system-wide installs, paid operations, external uploads, or large model downloads. Explain only the capability actually needed and its known cost; do not guess download sizes, licensing thresholds, or completion times. If permission is declined or a dependency fails, report the specific limitation and choose a feasible direction. A missing render prerequisite is a real blocker to rendering, not permission to claim a finished file.

Track any new downloads or project caches and mention material leftovers at handoff. Remove only temporary artifacts you created, never pre-existing models, user media, or another project's cache.
