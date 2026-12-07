# Grant Proposal Workflow

An independent agent skill for aligning research questions, substudies, methods, data, outputs and figures with a grant call and application template.

[中文说明](README.zh-CN.md) · [Skill instructions](skills/grant-proposal-workflow/SKILL.md)

## Features

- Read current call requirements, template structure, word-count rules and anonymity constraints.
- Map each module's question, input, task, method/data, validation, output and next use.
- Distinguish parallel substudies from sequential research modules.
- Align the overall route, module figures and manuscript terminology.
- Preserve evidence integrity and verify template/figure delivery.

The guidance draws on national, municipal and university grant workflows. It carries no fixed annual requirements and includes no unpublished application text.

## Install

```sh
git clone https://github.com/DongFFF/grant-proposal-workflow.git
cd grant-proposal-workflow
python tools/install_skills.py --dry-run
python tools/install_skills.py
```

Installs only this skill to `$CODEX_HOME/skills` or `~/.codex/skills`. Existing installations are skipped; `--replace` first backs up the old directory. Use `--dest` for another compatible agent's skill folder, then reload the agent's skills.

```text
Use $grant-proposal-workflow to map this proposal's questions, substudies, methods, data, outputs and figures to the supplied call.
```

Start with the [design mapping template](skills/grant-proposal-workflow/references/design-mapping.md). It is an adaptable synthetic example, not a mandatory four-module structure.

For figure production, the separate [Publication Chart Skill](https://github.com/DongFFF/publication-chart-skill) is optional. This skill remains usable without it. Word/PDF creation and rendering use the tools available in the agent's environment.

## Check

Python 3.10+; no additional packages are required for the bundled installer and validator.

```sh
python tools/validate_repo.py
python -m unittest discover -s tests -v
```

Two tests cover backup-aware installation; skill structure and local links are validated separately. These checks do not evaluate the scientific merit of a proposal. MIT licensed; extracted from [Research Workflow Skills](https://github.com/DongFFF/research-workflow-skills).
