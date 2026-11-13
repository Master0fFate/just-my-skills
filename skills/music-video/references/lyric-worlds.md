# Lyrics drive the world

Load for lyric-led videos, especially briefs asking for fast, flashy, disco, cosmic, or gold-dust motion. The failure to prevent is a lyric layer pasted over unrelated images or an endlessly drifting decorative shape. Removing interface clutter must not remove visual ambition.

## One authored event, two visible consequences

For each featured phrase, choose a relationship between its meaning and the environment. A verse can share a sustained transformation; not every line needs a literal illustration or a new effect. Keep the user's actual words unchanged.

Write a small event map in `DIRECTION.md`: source phrase, interpretation, environment action, lyric action, trigger time, and resulting state. The agent authors this map; do not ask the user to fill it in. Use verified word timings when available and label phrase-level timing honestly otherwise.

Examples are interpretations, not a keyword lookup table:

| Meaning or gesture | Environment | Type | Result |
| --- | --- | --- | --- |
| Coming together, attraction | Distant gold currents converge toward one focal region | Words settle toward the same region, then hold | A denser formation remains |
| Breaking free, release | A gathered formation ruptures into outward trajectories | The emphasized word releases along the same direction without losing readability | The space opens |
| Returning, circling, obsession | Dust bends into a coherent orbit with depth and occlusion | A restrained rotation or lateral arc follows that orbit | The orbit persists into the next phrase |
| Leaving, flying, acceleration | Near particles streak past while distant stars move less | Type makes a short directional entrance and stabilizes | The viewer enters a new depth relationship |
| Exposure, absence | A previously established field thins or parts | One word or phrase holds its place | Absence becomes the event rather than a new backdrop |

Do not automatically attach a burst to every line or infer visual meaning by matching individual words in code. Interpret the whole phrase and the song's context. Repeating one action under different words is still a generic visualizer.

## Share the timing and state

Evaluate the authored event once from absolute source frame, then pass that state to both the environment and typography. The trigger, progress, direction, and focal relationship must agree. Color matching alone is not coupling.

An event needs an anticipation or established starting state, a readable action, and a consequence. A repeated authored action must still make a geometric gesture; if the intention is no new event, leave that line unmapped rather than replaying only a text pulse. Preserve the changed state through lyric gaps and instrumental tails where appropriate. Do not snap back to an idle default whenever a caption disappears. A later event can transform the previous result.

Use stable particle identities and frame-evaluable trajectories. Changing a cue must change the spatial behavior, not regenerate an unrelated random cloud. A direct seek to a later frame must reproduce the same state without playing earlier frames first. Timing/energy analysis may shape the intensity, but it does not determine lyric meaning.

The quick template's cue-level `visual` contract supplies an authored action, its source-frame trigger, and intensity. Read the actual types in `templates/lyricsData.ts.template`. Its shared state drives the background and focal type; lines without a new event continue the established world. Audio-present lyric exports reject a completely unmapped lyric track instead of silently exporting captions over an unrelated loop. That validation proves a map exists, not that the mapping is artistically good.

## Space, gold dust, disco

For a brief like “dynamic space and gold dust, disco, flashier, faster,” build an active spatial world, not a static space photograph with a slow zoom.

- Establish deep indigo or near-black space with distinguishable near, middle, and distant layers. Far stars stay fine; near flecks have greater parallax and directional trails. Depth is more important than particle count.
- Give the gold dust a coherent form: a flowing current, a tightening vortex, a suspended arch, or a formation that breaks open. Use bright restrained cores, warm gold midtones, and darker bronze volume. Equal-sized yellow dots scattered uniformly are not gold dust.
- Place the strongest gold event around or behind the lyric's focal region while protecting the letterforms. Let some foreground fragments pass outside the reading area. The scene must have depth without burying the words.
- Use selective disco-like reflection sweeps, moving light ribbons, and localized glints. Make “flashier” mean a dramatic local reveal, a faster crossing, or a stronger specular accent—not a full-frame white overlay.
- Let phrase arrivals drive a gather, burst, orbit, or depth rush. Use short accelerated transitions followed by enough readable hold. Vary direction, spatial scale, and camera distance across phrases; do not keep a single looping field unchanged for the whole song.
- Let a repeated hook return to the same visual idea in a transformed state. A bigger particle count alone is not progression.

The quick template includes this treatment as a concrete reference implementation. It is not the mandated look for every genre. Change the world, palette, material, and event interpretation when the song calls for another identity. A quiet ambient brief can use subtler continuous transformations; an explicitly energetic disco brief must not quietly fall back to a barely moving abstract ribbon.

## Background quality is a release gate

Reject an energetic proof with any of these defects:

- A background image or shape could be replaced with any other image without affecting the lyric action.
- Only the text, opacity, or global scale changes; the environment has no authored spatial event.
- Motion becomes noticeable only when comparing widely separated screenshots.
- A static plate plus a slow pan is the entire treatment despite a request for fast animated space.
- Flat random specks, crushed dark detail, muddy gold, stretched imagery, or an obvious low-detail scaffold carry the frame.
- The requested gold world is only a microscopic perimeter of dots at phone size, or an oversized dark text mask hides nearly all the environment. Protect the reading area without erasing the imagery.
- A burst simply pushes every particle out of view and leaves a blank caption screen. Keep enough transformed material in the frame for the release and its consequence to read.
- Every phrase triggers the same spring and the same particle burst.
- Effects obscure the words, or the text becomes so small that motion is merely hiding a readability failure.

A photograph can still be excellent material: animate meaningful depth, occlusion, lighting, deformation, or a sequence of authored shots when the brief calls for it. Reject low-quality assets rather than trying to bury them under particles or grain. Do not blame missing image-generation tools; a coherent procedural world is a valid solution.

## Review motion, not a promise

Render a representative moving proof with at least two different authored lyric/environment events for an energetic lyric brief. Include the lead-in, trigger, transformation, and hold or hand-off. Inspect consecutive frames around each trigger and the encoded clip at normal speed, with the recording when available. Review at the intended aspect and phone-size viewing scale.

Perform two diagnostic checks:

1. Keep the event time and particle seeds fixed but change the authored action. The environment must change geometrically, not only the text or color. This checks the coupling path.
2. Temporarily hide the lyrics. The environment should still contain the planned event. Restore the text and verify both actions meet at the intended moment without fighting for attention.

These checks cannot prove that viewers will love the result. A technical pass is not a creative pass. If the proof feels flat, incoherent, or unrelated to the lyric, revise the shot or event before building the rest. Never claim universal appeal or that another weak result is impossible.

Keep the [deterministic timing contract](audio-reactivity.md), [type readability](kinetic-typography.md), and [effect comfort rules](visual-effects.md). Fast movement and localized sparkle are not permission for rapid large-area contrast inversions or an unreviewed strobe sequence.
