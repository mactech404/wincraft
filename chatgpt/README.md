<!-- Wincraft v0.4.5 · Created 2026-11-29 by Damir Mustafic <mactech404@gmail.com> · MIT License -->
# Wincraft for ChatGPT and Codex

Wincraft also runs as an [agent skill](https://developers.openai.com/codex/skills) in OpenAI's tools. It is the same skill used for GitHub Copilot, in [`copilot/wincraft/`](../copilot/wincraft/), so there is one version to maintain.

| Where | Status |
|---|---|
| **Codex CLI** (and the Codex app / IDE extension) | Tested, works with files |
| **ChatGPT app** (Plugins / Skills) | Installs from the zip or the repository. Full runs not tested. See below |

## Codex CLI

Copy the folder into your project, or into `~/.agents/skills/` for every project:

```bash
mkdir -p .agents/skills
cp -R path/to/wincraft/copilot/wincraft .agents/skills/wincraft
```

Then ask for what you want and name the skill:

```
$wincraft I want to add price-drop alerts for buyers watching an item.
```

Wincraft sets itself up on the first run, researches the idea, writes `product/` and `initiatives/` files, and stops at your decision gates.

**Tested:** Codex CLI 0.172.0, empty project with a one-line README, prompt "add auction end-time reminders, no data yet". The skill ran, wrote the discovery, PRD, decisions, state and interview-kit files, cited three sources with access dates, and stopped at the Intent gate with size M, Low confidence, and the options proceed, test first, stop. Not tested: Construct and Operate stages, and the Codex app.

## ChatGPT app

OpenAI's help page says Skills are available to eligible ChatGPT Business, Enterprise, Healthcare and Edu workspaces, subject to workspace settings. Free, Plus and Pro are not listed.

**From the repository.** Add a plugin marketplace with these values:

| Field | Value |
|---|---|
| Source | `mactech404/wincraft` |
| Branch or ref | leave empty, or `main` |
| Path or sparse path | leave empty |

Then install **Wincraft** from that marketplace. If you see "marketplace root does not contain a supported manifest", a path was filled in: clear it and add the marketplace again.

**From the zip.**

1. Download `wincraft-skill-chatgpt-<version>.zip` from the [releases page](https://github.com/mactech404/wincraft/releases).
2. In ChatGPT, open **Plugins**, add a plugin, and upload the zip. (Path used when tested: **Plugins → Plugin Directory → Skills → Add → Upload from your computer**. Menu names may change.)
3. Install it from the plugin page (**Install plugin**).
4. Start a chat and invoke it with `@wincraft`, for example `@wincraft I want to add price-drop alerts`. This works for the plugin and its skill.

Things to know:
- **Install tested.** The zip uploads and installs in the ChatGPT app, and shows the Wincraft name, version, developer and icon. A full run in ChatGPT has not been tested. OpenAI does not document every upload rule, and the first zip layout was rejected, so the zip uses the plugin layout the uploader asked for: `skills/wincraft/SKILL.md` at the root of the archive, with no wrapper folder. It also carries a `.codex-plugin/plugin.json` manifest and icons, so ChatGPT shows the name, version, links and icon.
- **Files.** ChatGPT may not be able to write project files. If it cannot, Wincraft shows each document in the chat instead, under the file name it would have used. Copy them into your project yourself.
- **Your project.** For best results, use Wincraft from inside your project (a ChatGPT project or workspace that contains your files), so it can read `CLAUDE.md`, `AGENTS.md`, your README and docs. In a plain chat with no files, paste or attach what matters; otherwise it starts from the idea alone.
- ChatGPT scans uploaded skills. A skill marked "Needs Review" or "Blocked" cannot be used until it passes.

## Rebuild

This also regenerates `chatgpt/wincraft/`, the installable copy. Don't edit that folder by hand.

```bash
bash extras/copilot/build.sh
```
