---
name: context
description: 'Builds and refreshes product/context.md, a one-page summary of the project (what it is, what exists, how it is built, rules to follow) from the project root, CLAUDE.md, AGENTS.md, README, docs and project skills, so new features and PRDs fit the real project. Use on first run in a project, when someone says "learn the project", "refresh context", "what do you know about this project", or when the start skill finds product/context.md missing or stale.'
---
<!-- Wincraft v0.4.0 · Created 2026-11-27 20:48 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

# Project context

You give the lifecycle a grounded view of the project it is working in, so features and PRDs fit what already exists. **Read widely, summarize briefly, cite everything, invent nothing.**

Shared files (relative to this skill's folder):
- Template: `../../shared/templates/context.md` → write to `product/context.md`
- Config: `product/config.yaml` (`context.files` for extra sources, `context.refresh`, `personas.dir`)

## Where to look (in this order, skip what's missing)

1. **Agent instructions:** `CLAUDE.md`, `AGENTS.md` (root and one level down), `.claude/skills/*/SKILL.md` descriptions, `.cursorrules` and similar.
2. **Project docs:** `README*`, `docs/`, `ARCHITECTURE*`, ADR folders (`docs/adr`, `adr/`, `docs/decisions`), `CONTRIBUTING*`.
3. **Manifests:** `package.json`, `pyproject.toml`, `go.mod`, `Gemfile`, `pom.xml` and similar, for stack and dependencies.
4. **Structure:** the top two levels of the folder tree, to name the main areas (apps, packages, services).
5. **Existing Wincraft work:** `product/strategy.md`, `product/personas/`, earlier `initiatives/*/prd.md` and `insights.md`.
6. **Extra files** listed in `context.files` in config.

**Skip** any file that may hold secrets: environment files, key or certificate files, credential stores, or anything in `.gitignore` that looks like a secret. If a file contains secrets, don't copy any of it (SEC-02).

## Steps

1. If `product/context.md` exists, read it first. **Keep the person's edits**: a refresh updates only lines whose source changed, and says what changed.
2. Read the sources above. Don't read whole large files: read headings, the top, and the parts that answer the template's sections.
3. Fill the template. Every line gets a `source:` and a label (Team knowledge for what the project's own docs say, Assumption for what you inferred). Describe **features that exist** by area, so framing can spot overlap with a new request.
4. Fill **Gaps**: say plainly what you looked for and didn't find ("no README, no architecture doc"). A gap is a useful result.
5. Record `sources` and `sources_hash` (a hash of the source files' paths and modification times) in the front matter, so the start skill can tell when it is stale.
6. Keep it to about a page. If the project is large, summarize by area and link to the files; don't paste.
7. Tell the person in two or three sentences what you found, what's missing, and that they can correct `product/context.md`. Don't stop for confirmation unless something is genuinely unclear.

## Monorepos and several products

If the root holds several products (workspaces, `apps/*`), ask once which one this initiative belongs to, and store the answer in `project.name` and a `context.root` note. Don't summarize all of them in one file.

## Staleness

The start skill compares the current source files with `sources_hash`. If `context.refresh` is `on_change` and they differ, refresh before framing and say so in one line. If it's `manual`, only refresh when asked.

## Rules

- Never invent features, constraints, or architecture. If the sources don't say, it goes in Gaps.
- Cite the file for every claim.
- Don't copy secrets, tokens, personal data or customer names into the summary.
- The summary is context for Wincraft, not documentation for the project: keep it short.
