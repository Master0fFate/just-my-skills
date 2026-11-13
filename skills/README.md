# Skill pack

Twelve primary skills. Nine on-demand Sexyness playbooks. One owner per job.
Use the smallest route that produces the requested result; do not stack general
planning, audit, and polish loops on every task.

## Primary skills

| Skill | Use it for | Not its job |
| --- | --- | --- |
| [adaptive-orchestrator](adaptive-orchestrator/SKILL.md) | Coordinate useful independent workers, integrate evidence, verify results | Add a team to simple work or replace the task owner |
| [angelcore-design](angelcore-design/SKILL.md) | Angel Core 2026: hard-edged monochrome UI with chiaroscuro whitewashed light, strict duotone, ornaments, serif voice, dither, and terminal rules | Pastel angelcore, generic dark UI, or a mandatory mascot/layout |
| [borderless-design](borderless-design/SKILL.md) | Floating slate-glass UI: translucent panels, backdrop blur, ambient depth, restrained glow, accessible states, and light/dark themes | Removing keyboard focus, opaque-only minimalism, or imposing glass on an existing brand |
| [calibrate-how-we-work](calibrate-how-we-work/SKILL.md) | Explicit interview and approved durable collaboration profile | Ordinary task questions or unsolicited profiling |
| [deep-work](deep-work/SKILL.md) | Explicitly requested high-effort work: three candidate attempts, three challenge reviews, repair, and a fresh acceptance check | A default for ordinary requests or a stand-in for real verification |
| [explain](explain/SKILL.md) | Beginner explanations and useful visual HTML artifacts | Forced insults, mandatory files, or media-generation substitutes |
| [music-video](music-video/SKILL.md) | Beat-synced music videos for a song: a story and color script, lyrics as motion graphics inside cinematic scenes, Remotion + Three.js + GSAP, platform exports for X, TikTok, Reels and Shorts; probes the machine and offers optional upgrades (beat analysis, Whisper word timing, imagegen-cc plates) | Plain subtitle videos, editing existing footage, or lyrics the user didn't provide |
| [planner-omega](planner-omega/SKILL.md) | Executable plans, brainstorm convergence, prompt specifications | Endless clarification or implementation without permission |
| [retrofit](retrofit/SKILL.md) | A defined old-to-new migration with compatibility and data preservation | General cleanup or purely visual polish |
| [sexyness](sexyness/SKILL.md) | Scoped code, design, interaction, copy, architecture, measured performance, and public-website readiness | Broad readiness audits or a second general planning system |
| [shipshape](shipshape/SKILL.md) | Broad audit/fix/recheck, scored assessment, refinement, process simplification | Silent edits in an audit or unsupported readiness claims |
| [uncluttered-design](uncluttered-design/SKILL.md) | One job per frame for any visual: pages, app screens, dashboards, slides, posters, charts, diagrams | Stripping content the viewer needs or replacing a named style such as angelcore-design |

## Sexyness playbooks

The root router loads only what the task needs. Pi's `disable-model-invocation`
flag hides these from automatic prompt entries while keeping explicit commands and direct
file loading available. Other hosts may apply different discovery rules.

| Playbook | Owns |
| --- | --- |
| [code-sexyness](sexyness/subskills/code-sexyness/SKILL.md) | Implementation, debugging, local refactoring, rapid verified iteration |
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
not needed to load skills. Keep backups outside any skill-discovery directory. Remove retired installed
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
