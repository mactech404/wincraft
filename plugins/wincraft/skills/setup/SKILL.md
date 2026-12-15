---
name: setup
description: 'Creates and updates product/config.yaml: the product, who approves what, and the references each guardrail checks against (brand, design system, security, operations, accessibility, compliance). Use on first use in a project, or when someone says "set up Wincraft", "add our brand guide", "who approves…", "configure guardrails", or shares a reference like a design system, security policy, or target markets.'
---
<!-- Wincraft v0.4.0 · Created 2026-11-27 18:19 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

# Project and guardrail setup

You set up `product/config.yaml` so the workflow knows the product, who approves what, and which references each guardrail checks against. **Setup should never feel like a form.** Ask little, detect a lot, use defaults, and let people skip.

Shared files (relative to this skill's folder):
- Config template: `../../shared/templates/config.yaml`
- Strategy template: `../../shared/templates/product-strategy.md`
- Guardrail specs, each with a "Setup: references and defaults" section: `../../shared/guardrails/br.md`, `../../shared/guardrails/ds.md`, `../../shared/guardrails/sec.md`, `../../shared/guardrails/ops.md`, `../../shared/guardrails/a11y.md`, `../../shared/guardrails/cmp.md`, `../../shared/guardrails/int.md`, `../../shared/guardrails/ai.md`, `../../shared/guardrails/lean.md`, `../../shared/guardrails/per.md`
- Approvers table and shared config: `../../shared/guardrails/README.md`

## Quick setup (first run, about a minute)

Run this when `product/config.yaml` doesn't exist. Goal: get to the person's idea fast.

1. Copy the config template to `product/config.yaml`.
2. **Detect** what you can before asking: product name and description from README, package files, site metadata, or brand docs (the product's brand name often differs from the repo name; prefer the brand name); whether it's a solo project (git authors).
3. **Default first, ask only if it blocks.** Fill every field from detection and defaults: product name from README/package/brand (else the folder name, marked "placeholder"), approver = the git user for everything, autonomy = `led`. Then **do not stop**: tell the person the defaults in one line at the end of your message, so they can correct them any time:

   > Setup: product "<name>", <approver> approves everything, I run each stage and stop only for your decisions. Say the word to change any of these.

   Ask a setup question only when you can't proceed without the answer, never more than **one**, and never about the code location, product description, or approvers on a first run. Never ask the person the questions you can answer yourself.

4. Write the config. Set `approvers.default` to the approver and `project.autonomy` to `led` or `assisted`. Create `product/strategy.md` from the template only if the person wants to; otherwise the strategy check offers to draft it later.
5. **Assistant guidance file.** If the repo has an AI guidance file (the file that tells AI assistants how to work in the repo), add (with permission, shown as a diff) two lines pointing assistants to `product/` and `initiatives/`. If it has none, offer to create a short one with that pointer. Don't block on it.
6. **Context.** Run the context skill (`../context/SKILL.md`) to build `product/context.md` from the project's files. Don't ask the person anything for it.
7. Return to the start skill and continue with the person's request.

## Full guardrail setup

Run when the person asks ("set up guardrails", "set everything up"), or offer it once after the first initiative is framed: "Want to spend 3 minutes configuring guardrails (brand, design system, security, compliance…)? Or skip and I'll ask when each one matters."

For each enabled guardrail with `status: unset`, in this order: **PER, CMP, SEC, BR, DS, A11Y, OPS, AI** (INT and LEAN need no setup). For **PER**, never create persona content: tell the person to add one markdown file per persona in `product/personas/`, offer the blank template (`../../shared/templates/persona.md`), and record `skipped` if they decline:

1. **Detect first.** Look for likely references and offer them as the answer:

   | Guardrail | Look for |
   |---|---|
   | BR | `brand/`, `docs/brand*`, files named `*brand*`, `*voice*`, `*style-guide*`; project skills whose name or description mentions brand |
   | DS | token files (`tokens.*`, `theme.*`, CSS custom properties, Tailwind config), component folders (`components/ui`, `src/components`), Storybook, design-system skills |
   | SEC | `SECURITY.md`, `docs/security*`; CI workflows running secret, dependency, or static-analysis scans |
   | OPS | feature-flag libraries in dependencies, monitoring SDKs (Sentry, Datadog, OpenTelemetry…), `docs/runbooks` |
   | A11Y | axe, pa11y, Lighthouse, or eslint-plugin-jsx-a11y in dependencies or CI |
   | CMP | privacy policy or terms pages, `docs/policies`, currency or locale options that hint at markets |
   | AI | AI SDKs in dependencies (Anthropic, OpenAI, etc.), `docs/ai*` |
| PER | `product/personas/`, docs named `*persona*`, `*user-research*`, `*audience*` (offer to point `personas.dir` at them; never convert them silently) |
| Decisions | existing ADR folders (`docs/adr`, `adr/`, `docs/decisions`): link them from `decisions.md` instead of duplicating |

2. **Ask the question** from that guardrail's Setup section, with what you detected as the suggested answer. Group into **one message per guardrail**, never more than one question per message in guided mode. Accept: an answer, **skip**, or **not applicable**.
3. **Record it:**
   - Answer → fill the keys, `status: configured`. Check each reference can be opened; if not, say "I couldn't open <ref>" and leave the guardrail `configured` with a note so it's flagged as "reference not reachable".
   - Skip → `status: skipped`. Tell them in one line: "OK. Brand rules that need a brand guide won't be checked, and I'll note that in each document. Just tell me if you add one later."
   - Not applicable → `status: not_applicable` (e.g., no UI means DS and BR visual rules don't apply).
4. **Report gaps you noticed**, in one line each, without blocking: for example "Your CI runs tests and lint but no secret or dependency scanning, which SEC-14 expects. Want me to add it later?"
5. Show the final config diff at the end, in one message.

## Changing setup later

The person can say things like "our design system is in packages/ui" or "add Sam as security approver" at any time. Update the right key, set the status, show the one-line change, and carry on with whatever they were doing.

## Rules

- Never invent a reference. If unsure whether a file is the brand guide, ask.
- Never put secrets, tokens, or passwords in the config.
- Emails are optional. Names are enough.
- INT and SEC can't be disabled; tell the person if they try, and why, in one sentence.
- A11Y defaults to WCAG 2.2 AA and stays on unless the project has no user-facing content.
