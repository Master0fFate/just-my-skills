# Skill pack

Ten primary skills, nine on-demand Sexyness playbooks, and three design systems.
One owner per job.
Use the smallest route that produces the requested result; do not stack general
planning, audit, and polish loops on every task.

## Primary skills

| Skill | Use it for | Not its job |
| --- | --- | --- |
| [design-systems](design-systems/SKILL.md) | Choose and apply Cassette Retrofuturism, Premium Design, or AngelCore Design | Imposing a named style on unrelated work |
| [calibrate-how-we-work](calibrate-how-we-work/SKILL.md) | Explicit interview and approved durable collaboration profile | Ordinary task questions or unsolicited profiling |
| [deep-work](deep-work/SKILL.md) | Explicit high-effort work: three candidate attempts and three challenge reviews, or the opt-in [Gauntlet Loop](deep-work/references/gauntlet-loop.md) for benchmark-gated slices | A default for ordinary requests or a stand-in for real verification |
| [explain](explain/SKILL.md) | Beginner explanations and useful visual HTML artifacts | Forced insults, mandatory files, or media-generation substitutes |
| [music-video](music-video/SKILL.md) | Beat-synced music videos for a song: a story and color script, lyrics as motion graphics inside cinematic scenes, Remotion + Three.js + GSAP, platform exports for X, TikTok, Reels and Shorts; probes the machine and offers optional upgrades (beat analysis, Whisper word timing, imagegen-cc plates) | Plain subtitle videos, editing existing footage, or lyrics the user didn't provide |
| [planner-omega](planner-omega/SKILL.md) | Executable plans, brainstorm convergence, prompt specifications | Endless clarification or implementation without permission |
| [retrofit](retrofit/SKILL.md) | A defined old-to-new migration with compatibility and data preservation | General cleanup or purely visual polish |
| [sexyness](sexyness/SKILL.md) | Scoped code, design, interaction, copy, architecture, measured performance, and public-website readiness | Broad readiness audits or a second general planning system |
| [shipshape](shipshape/SKILL.md) | Broad audit/fix/recheck, scored assessment, refinement, process simplification | Silent edits in an audit or unsupported readiness claims |
| [uncluttered-design](uncluttered-design/SKILL.md) | One job per frame for any visual: pages, app screens, dashboards, slides, posters, charts, diagrams | Stripping content the viewer needs or replacing a named style such as angelcore-design |

Gauntlet Loop replaces the standard Deep Work workflow for that run. A blind
pass requires a critic in a separate context; same-context checks can provide
evidence but do not count as a blind pass.

## Design systems

The wrapper presents the options and a project-specific recommendation when no
style has been chosen. An explicit choice goes straight to its nested skill.
Pi's `disable-model-invocation` flag hides the nested entries from automatic
prompt entries; other hosts may discover them differently. Install the complete
`design-systems` folder so each style keeps its own references and assets.

| Design system | Character |
| --- | --- |
| [cassette-retrofuturism](design-systems/subskills/cassette-retrofuturism/SKILL.md) | Red phosphor, scan lines, and 1980s electronic graphics |
| [premium-design](design-systems/subskills/premium-design/SKILL.md) | Restrained dark gradient cards and fluid native motion |
| [angelcore-design](design-systems/subskills/angelcore-design/SKILL.md) | Hard-edged monochrome UI and whitewashed light |

## Sexyness playbooks

The root router loads only what the task needs. Pi's `disable-model-invocation`
flag hides these from automatic prompt entries while keeping explicit commands and direct
file loading available. Other hosts may apply different discovery rules.

| Playbook | Owns |
| --- | --- |
| [code-sexyness](sexyness/subskills/code-sexyness/SKILL.md) | Implementation, debugging, local refactoring, behavior-preserving deletion, rapid verified iteration |
| [design-sexyness](sexyness/subskills/design-sexyness/SKILL.md) | Visual layout, hierarchy, typography, responsive design, tokens |
| [smoothness-sexyness](sexyness/subskills/smoothness-sexyness/SKILL.md) | Animation, interruption, async correctness, state continuity |
| [performance-sexyness](sexyness/subskills/performance-sexyness/SKILL.md) | Measured runtime and resource optimization |
| [architecture-sexyness](sexyness/subskills/architecture-sexyness/SKILL.md) | Cross-module ownership, state flow, dependency and boundary contracts |
| [copy-sexyness](sexyness/subskills/copy-sexyness/SKILL.md) | Meaning-preserving human prose and product language |
| [imagegen-sexyness](sexyness/subskills/imagegen-sexyness/SKILL.md) | Requested image concepts/assets through a real host tool |
| [accessibility-sexyness](sexyness/subskills/accessibility-sexyness/SKILL.md) | Explicit accessibility audit/fix and applicable requirements |
| [website-readiness-sexyness](sexyness/subskills/website-readiness-sexyness/SKILL.md) | Public-website launch completeness and scoped readiness checks |

## Migration map

Retired names are not forwarding skills. Their useful methods are integrated in
the maintained owner; do not install both the old folder and its replacement.

| Retired name | Maintained owner | What moved |
| --- | --- | --- |
| angelcore-design (standalone) | design-systems → angelcore-design | Full style and supporting assets; remove an older standalone install to avoid duplicate discovery |
| accelerate | sexyness → code-sexyness | Short build/test/learn increments and honest handoff |
| animate-sexyness | smoothness-sexyness | Purposeful, interruptible motion and tuning rules |
| brainstorm-funnel | planner-omega | Capture, unique idea traceability, evidence, challenge, convergence |
| precision-architect | planner-omega | Prompt specification and handoff without clarification deadlock |
| iterative-refinement | shipshape | Acceptance-driven review, repair, regression, stop rules |
| universal-auditor | shipshape | Optional scored dimensions, material findings, evidence limits |
| elon-five-principles | shipshape | Challenge, delete, simplify, accelerate, automate |

## Installation and maintenance

Copy only the complete `skills/<name>` folders you want, including linked
references, assets, and scripts, to `~/.agents/skills/<name>` where your host
supports that location. Other hosts may use different paths. Agent instructions
are optional and maintained separately. Python and development dependencies are
not needed to load skills. If migrating an existing checkout, local AngelCore
cover references under the old `skills/angelcore-design/references/look/` path
are ignored and are not moved by Git. If needed, copy them privately into the
new nested skill's `references/look/` directory; do not publish them. Keep
backups outside any skill-discovery directory. Remove retired installed
folders when adopting this pack, and refresh the host's skill catalog. Editing
this repository does **not** update global skill installations automatically.

Do not copy a linked method into a second competing skill. Keep routing in the
core and detail in references. Preserve licenses and attribution with retained
third-party material. See the [audit record](https://github.com/Master0fFate/just-my-skills/blob/main/docs/skill-audit.md) for coverage,
decisions, evidence, and remaining limits.

Testing and evaluation require the full source checkout; GitHub source downloads
and `git archive main` omit maintenance files. From the repository root:

```sh
python -m pip install -r requirements-dev.txt
python scripts/validate_skills.py
python -m unittest discover -s tests -v
```

The validator checks metadata, names, catalog coverage, local link targets, and
JSON syntax. It does not prove model behavior, visual appeal, remote link
availability, or every Markdown fragment anchor. Behavioral cases in `tests/`
are evaluation specifications; run them with the intended host/model before
making model-quality claims.
