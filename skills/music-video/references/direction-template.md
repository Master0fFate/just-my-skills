# Direction document

Use the outline below for `PROJECT/DIRECTION.md`. Replace placeholders with decisions, omit irrelevant fields, and keep it useful to a builder. This is a creative contract, not a metadata form. A working project name is enough; title and artist need not appear in either the brief or the picture.

# <Working project name>

## Source and intent

Project: `<absolute project path>`
Source audio: `<actual file and verified duration>`
Frame: `<width × height, fps, destination if known>`
Evidence: `<what was heard, supplied, or measured; what remains uncertain>`

Thesis: `<one specific visual proposition and how it changes over the recording>`

The viewer should feel `<intended experience>`. This direction belongs to the recording because `<specific sonic, contextual, or lyrical evidence>`. Lyrics are `<absent, selective, or central; source and timing confidence if used>`.

## Visual identity

Hero image: `<subject, silhouette, composition, light, and negative space>`.

Shape: `<recognizable geometry>`.
Material: `<surface and physical behavior>`.
Space: `<scale, depth, horizon, camera relationship>`.
Motion: `<weight, restraint, allowed transformations>`.
Color and value: `<palette relationships and their development; no mandatory reveal>`.
Typography, if used: `<role, faces, hierarchy, legibility, timing policy>`.

References are vocabulary, not a reproduction target. Optional inherited archetype: `<only if useful; invent another freely>`.

Do not include: `<project-specific visual clichés or tempting distractions>`.
Graphics/credits: `<requested items or none; a diegetic object needs a dramatic purpose>`. No default player UI, title/artist overlay, timecode, beat marks, meters, labels, stickers, or counters.

## Form and development

Motif: `<initial state, changed states, consequence, payoff>`.
Quiet treatment: `<framing, density, movement, duration>`.
Peak treatment: `<meaningful contrast, not just more effects>`.
Repeated sections: `<what changes in each return and why>`.
Ending: `<resolution, changed return, refusal, or deliberate unresolved hold>`.

## Shot plan

Use section/phrase ranges supported by the source. A shot may span multiple lyric lines. Record a few selected sync events rather than prescribing activity on every beat.

For each shot or reusable visual family:

- Range: `<global source seconds; shared cut boundary with neighboring shot>`.
- Purpose: `<what the viewer learns or feels>`.
- First image: `<subject placement, depth, light>`.
- Action: `<one legible event and what stays still>`.
- Camera: `<fixed or a motivated move; start and end composition>`.
- Timing: `<verified event, phrase-paced move, or deliberate hold>`.
- Exit: `<cut/match/reveal/dissolve and the next shot's relationship>`.
- Repetition: `<changed state for later appearances, if relevant>`.
- Assets/owner: `<files or bounded ownership where collaboration is available>`.

## Lyric/environment events

For lyric-led work, author the map yourself from verified words and the brief. For each featured phrase, record `<source phrase → intended meaning → environment action → type action → trigger/source-frame and timing confidence → lasting result>`. Unfeatured lines may hold or develop the established world. A shared event drives type and environment; do not invent keyword-matching rules or merely place a caption over a stock image.

For an energetic space/gold-dust/disco brief, specify depth layers, the gold formation, speed changes, local reflection accents, and the protected reading area. Name two genuinely different actions to prove in motion. Read `lyric-worlds.md` before implementing.

## Creative proof

Passage: `<representative source range>`.
Must prove: `<hero image, transformation, and hand-off or sustained attention; dynamic contrast only where the recording calls for it>`.
Revision trigger: `<what would show the concept is generic, unreadable, unconvincing, or disconnected from the words; for an energetic brief, slow wallpaper is a failure>`.
Lyric-led proof: `<two event ranges with lead-in, trigger, transformation, hold/hand-off; verify both background and type respond>`. Omit this only for a non-lyric or intentionally sustained brief.

Do not expand into the full timeline until this proof works in motion with the recording, or clearly report that audiovisual review was unavailable.

## Build contract

Read `<SKILL>/references/stack.md` and existing project code before changing it. Main route uses `Video`, `src/index.ts`, and config `AUDIO`, `FPS`, `ASPECT`, `SAFE`, `color`. Quick route uses `MusicVideo` and `src/lyricsData.ts`; do not mix contracts. Keep pinned dependency versions aligned.

Use global source time for audio, lyrics, and analysis; scene-local time for choreography. All animation must resolve deterministically when seeking directly to any frame. Use shared rounded, half-open shot boundaries. Preserve the verified full audio tail and mount the source recording once. Word spreading is approximate unless aligned and checked.

Safe area: `<destination-informed margins and what may crop>`.
Assets: `<actual available files, provenance/permissions, acquisition needs>`.
Performance constraints: `<measured bottlenecks or budget, not assumed hardware promises>`.

Do not use full-screen flashes or rapid contrast inversions by default. Any deliberate high-risk effect needs separate review; opacity or a frequency shortcut does not establish safety.

## Acceptance and handoff

Creative gates: distinctive hero image, readable transformation, coherent identity, section contrast, evolved returns, earned ending, no swap-any-song loop or ornamental UI.
Technical gates: typecheck, correct duration/source playback, deterministic seeking, no missing assets or frames, reviewed transitions, output decode and audiovisual checks.

Report checked ranges, output paths, and remaining uncertainty. Do not call an unreviewed render exceptional because the command succeeded. Remove only temporary files created for this project. When work is shared, list owned files and integration points explicitly; no worker edits another owner's files or installs packages without authorization.
