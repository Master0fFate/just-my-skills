# Typography as direction

Load only when text belongs in the film. A non-lyric video can contain no text at all. Selective lyric moments, a typographic protagonist, or a fully lyric-led film are different choices; choose deliberately rather than captioning every shot by default.

## Give text a role

Decide whether a phrase is read, felt as a mass, embedded in the world, or transformed into space. If the audience must read it, protect its readable state before distorting it. If the words are the hero image, design their silhouette, scale, material, and relationship to the frame as carefully as a physical subject.

No literal pun is owed to a lyric. An abstract sustained shot can carry a verse more truthfully than illustrating each noun. Do not add invented ad-libs, slogans, stamps, badges, track metadata, or counters to make a sparse layout seem busy. Requested credits and justified diegetic text remain opt-in.

## Connect type to the environment

In lyric-led work, use the event map in [lyrics drive the world](lyric-worlds.md). A featured phrase changes the environment, and the text responds through the same event's timing, direction, focal point, or material behavior. Attraction can pull dust and type toward a shared region; release can scatter the formation while the word makes one readable outward gesture. Do not animate the phrase and background with two unrelated clocks or use matching color as the only relationship.

For fast disco/cosmic briefs, make entrances and transitions energetic while keeping a stable readable state. Protect the lyric against bright dust, preserve unsung-word timing, and let the environment carry most of the sustained movement after the phrase lands. See the quick template's shared visual state as one implementation, not a fixed look for every song.

## Timing without false precision

Use only supplied lyrics or a checked transcription of the supplied recording; never fetch or guess the words. Keep verified text even if automatic recognition disagrees. When words are uncertain, omit them or state the uncertainty rather than shipping an invented line.

Line timings do not imply word alignment. The starter's `line(id).words` and `useWords(id)` may contain syllable-weighted fallback timing. `words.py` can produce recognition-assisted estimates and spread unmatched words; it is not a guarantee of exact singing alignment. Check important entrances against the recording and label approximate timing honestly.

Uniform word staggering is a visual treatment, not transcription. Showing a phrase at once, anticipating it, revealing a single word, or holding after the vocal can all be right. Exact word entrances are needed only when the creative promise depends on them. When synchronization is intended, use global source time rather than a sequence-local frame; see `audio-reactivity.md`.

Use half-open rounded frame cues. Hide an entrance before its actual cue; clamping a negative frame to zero can expose the first animation state early. Keep enough readable hold after an entrance, especially when the sung line is fast.

## Three practical constructions

### A phrase with weight

Set a short verified phrase in a heavy face with generous margins and a stable baseline. Let the main mass settle once, then hold. On a selected stressed word, change only that word's position or weight; do not respring the entire line on every beat. Use `spring()` with local cue age for the event and clamped interpolation for its readable hold. Pick overshoot by watching the phrase at actual size, not by copying a universal spring configuration.

### A typographic landscape

Place repeated verified text or abstract letterforms in depth as architecture, with a clear foreground silhouette and a restrained horizon. Let one camera move reveal a passage between forms across a whole phrase. Keep the opening readable if meaning matters; later perspective can turn the same words into structure. Repeated chorus returns can change the architecture's state rather than add more overlays. Use SVG/CSS depth when sufficient; choose 3D when lighting and occlusion are essential.

### A held word under pressure

Begin with one readable word in a quiet frame. Deform the surrounding material while its baseline remains fixed. Near a musical release, allow one measured width or spacing change, then leave the new state on screen. A variable font can carry this without scaling the letter strokes, provided its actual axes are loaded and supported. The starter's Archivo Variable has a width axis; verify browser output before relying on `fontStretch`. Continuous bass pumping is optional, not a requirement.

## Fit and hierarchy

Use a small purposeful type system. The starter's Archivo, Instrument Serif, and JetBrains Mono are available materials, not mandatory roles or a required trio. Add a font only when the concept needs it, load it through the project's font setup, and confirm licensing for the intended use.

Fit the longest actual phrase, not a convenient sample. Measure line breaks, counter shapes, clipping, and edge crops in the target aspect and at mobile viewing size. Use the project's `SAFE` values as a starting margin; destination UI and reframing may require different protection. Cropping a word can be intentional, but not when it destroys necessary meaning.

A type shadow, extrusion, trail, or blur must improve depth or gesture without hiding the text. Avoid tiny ghosted lyric layers that read as dirt. Let an intentional cut replace an elaborate exit when that preserves phrasing. A silent screenshot can prove composition; only playback with the recording can prove cadence.

## Implementation boundary

Full projects can use `Lyric` for a basic treatment and `useWords(id)` for authored layouts. Quick projects use their actual `LyricCue` type from `src/lyricsData.ts`; inspect the template before adding fields. Neither helper determines the creative direction. Keep the cue data separate from shot state, preserve the recording's complete tail, and do not add a title card merely because the lyrics have ended.
