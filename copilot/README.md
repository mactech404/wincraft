<!-- Wincraft v0.4.5 · Created 2026-11-29 by Damir Mustafic <mactech404@gmail.com> · MIT License -->
# Wincraft for GitHub Copilot

The same lean product workflow as the Claude plugin, packaged as a single [agent skill](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/create-skills) for **GitHub Copilot CLI** and **agent mode in VS Code**.

`copilot/wincraft/` is self-contained: one `SKILL.md` plus the stage instructions, guardrails and templates it reads. It is generated from the plugin, so both stay in step.

## Install

Straight from GitHub, with the GitHub CLI (version 2.90 or later). Run it in your project folder:

```bash
gh skill install mactech404/wincraft wincraft
```

This installs the latest release into `.agents/skills/`. Run `gh skill update` later to get new versions.

Or copy the folder into your project:

```bash
mkdir -p .github/skills
cp -R path/to/wincraft/copilot/wincraft .github/skills/wincraft
```

Or install it for all your projects (Copilot CLI):

```bash
copilot skill add path/to/wincraft/copilot/wincraft
```

Then start a session and run `/skills reload`, and check it with `/skills get wincraft`.

## Use

Say what you want, or name the skill:

```
I want to add price-drop alerts for buyers watching an item. Use the /wincraft skill.
```

For best results, start the session from your project's folder so it can read your existing context.

Wincraft sets itself up on the first run, reads your project's `CLAUDE.md`, `AGENTS.md`, README and docs, researches the idea, writes the discovery and PRD files under `initiatives/`, and stops at your decision gates.

## What is the same, and what differs

| | Claude plugin | Copilot skill |
|---|---|---|
| Process, gates, guardrails, templates | yes | same files |
| Outputs (`product/`, `initiatives/`) | yes | same |
| Install | `/plugin install` | copy folder or `copilot skill add` |
| Start | `/wincraft:start` or plain request | plain request or `/wincraft` |
| Stages (discovery, define, setup, context) | separate skills | loaded by the main skill from `stages/` |
| Evals and cost guard | yes | Claude only |

Web research uses whatever search and fetch tools your Copilot session has. With no web access, Wincraft says so and hands you desk research to do.

## Tested

Run with Copilot CLI 1.0.117 in an empty project containing only the skill and a one-line README. For "add auction end-time reminders, no data yet", the skill was found, set itself up, wrote `product/` and the initiative files (discovery, PRD, decisions, interview kit), and stopped at the Intent gate with the size, Low confidence, and an "External signal: Nothing found" note listing the searches it tried. It did not invent evidence or personas. Not yet tested: VS Code agent mode, and the Construct and Operate stages.

## Rebuild after changing the plugin

```bash
bash extras/copilot/build.sh
```
