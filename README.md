# just-my-skills

A personalized skill and agent collection for daily agent workflows. [regular updates]

## Layout

- `skills/` contains reusable LLM skills. Each skill lives in its own folder with a `SKILL.md`.
- [Skill catalog](skills/README.md): ten primary skills, on-demand playbooks and design systems, and migration routes.
- [Audit record](https://github.com/Master0fFate/just-my-skills/blob/main/docs/skill-audit.md): every original skill, consolidation decisions, checks, and limits.
- `agents/` contains reusable agent operating contracts. Each agent lives in its own folder with an `AGENTS.md`; see the [agent catalog](agents/README.md).
- A full source checkout also includes `docs/`, `scripts/`, and `tests/` for maintenance and evaluation.

## Install

Download the [skill pack](https://github.com/Master0fFate/just-my-skills/archive/refs/heads/main.zip). The archive contains `skills/`, `agents/`, this README, and the license. A clone contains the full source tree.

To build the same archive from a clone:

```sh
git archive --format=zip --output=just-my-skills.zip main
```

Copy only the complete `skills/<name>` folders you want into `~/.agents/skills/<name>` where your host supports that location. Keep each skill's references, assets, and other support files together. Other hosts use different paths; follow their discovery instructions. Agent instructions are optional and maintained separately in `agents/`. Python and development test dependencies are not needed to load skills.

### Run Gauntlet Loop in Pi

Install the complete [Deep Work](skills/deep-work/SKILL.md) skill folder, then run
`/skill:deep-work gauntlet <task>`. Include a real benchmark or reference if you
have one. Leave out `gauntlet` to run the standard Deep Work workflow.

## License

The [MIT license](LICENSE) covers the original software and documentation by Master0fFate in this repository. Keep the license and copyright notice with copies or substantial portions of that material.

- The Copy Sexyness playbook includes material adapted from Humanizer by Siqi Chen. Keep its [original MIT notice](skills/sexyness/subskills/copy-sexyness/LICENSE-humanizer) with that material.
- The [Fate UI reference screenshot](skills/design-systems/subskills/angelcore-design/references/target-ui.png) is for visual reference and is outside the scope of the MIT license. See the [Angelcore source notes](skills/design-systems/subskills/angelcore-design/references/sources.md).
- The [Cassette Retrofuturism visual anchor](skills/design-systems/subskills/cassette-retrofuturism/references/visual-anchor.png) is a frame from a Bethesda logo animation, included for personal reference, not product artwork, and is outside this repository's MIT license. Distribution permission is not established; confirm rights before redistributing it. See its [source notes](skills/design-systems/subskills/cassette-retrofuturism/references/sources.md).
