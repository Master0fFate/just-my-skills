# just-my-skills

A personalized skill and agent collection for daily agent workflows. [regular updates]

## Layout

- `skills/` contains reusable LLM skills. Each skill lives in its own folder with a `SKILL.md`.
- [Skill catalog](skills/README.md): eleven primary skills, nine on-demand playbooks, and migration routes.
- [Audit record](https://github.com/Master0fFate/just-my-skills/blob/main/docs/skill-audit.md): every original skill, consolidation decisions, checks, and limits.
- `agents/` contains reusable agent operating contracts. Each agent lives in its own folder with an `AGENTS.md`; see the [agent catalog](agents/README.md).
- A full source checkout also includes `docs/`, `scripts/`, and `tests/` for maintenance and evaluation.

## Install

Download the [skill pack](https://github.com/Master0fFate/just-my-skills/archive/refs/heads/main.zip). The archive contains `skills/`, `agents/`, and this README; ordinary clones contain the full source tree.

To build the same archive from a clone:

```sh
git archive --format=zip --output=../just-my-skills.zip main
```

Copy only the complete `skills/<name>` folders you want into `~/.agents/skills/<name>` where your host supports that location. Keep each skill's references, assets, and other support files together. Other hosts use different paths; follow their discovery instructions. Agent instructions are optional and maintained separately in `agents/`. Python and development test dependencies are not needed to load skills.
