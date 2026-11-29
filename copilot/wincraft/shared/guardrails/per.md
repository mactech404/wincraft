---
guardrail: PER
name: Personas
version: 0.1
status: draft
owner_role: Product Manager
---
<!-- Wincraft v0.4.0 · Created 2026-11-27 20:47 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

# PER: Personas guardrail

## 1. Purpose

Keep features tied to the people they are for. Every piece of scope Wincraft suggests names the persona it is intended for, so nobody builds "for users" in general.

**Wincraft never invents personas.** Personas come from the people who know the customers. If none exist, Wincraft says so, asks the person to create them, and carries on.

## 2. When it applies

Every initiative, at framing, discovery, the PRD, the spec, and the gates. All rules are **Warn**: they are called out, never blocking, including at the Intent gate.

## 3. Where personas live

One markdown file per persona, in the **project** (not the plugin), so plugin updates never overwrite them:

```
product/personas/
  README.md        (optional, ignored)
  persona-template.md   (optional copy of the template, ignored)
  P-01-casual-buyer.md
  P-02-power-seller.md
```

Rules for reading the folder:
- Read every `*.md` file except `README.md` and any file whose name contains `template`.
- A persona's ID comes from its front matter (`id: P-01`), else from the file name prefix.
- The folder is set by `personas.dir` in `product/config.yaml` (default `product/personas/`).
- Template for a new persona: `../templates/persona.md`.

## 4. Rules

| **ID** | **Rule** | **Level** | **Checked by** | **When** |
|---|---|---|---|---|
| PER-01 | Wincraft reads the persona folder before framing, discovery, the PRD and the spec. It never writes persona content on its own. | Warn | start, discovery, define | Each step |
| PER-02 | If no persona files exist, say so once per initiative ("Personas: none defined"), offer the blank template, and continue. Never draft, guess, or fill in a persona. | Warn | start | Framing |
| PER-03 | Every requirement, user story, and in-scope feature names the persona ID it is intended for. Where no personas exist, write "unspecified", not a made-up name. | Warn | define, spec | PRD, spec |
| PER-04 | The PRD's guardrails summary lists the personas used (IDs), or "(none defined)" when the folder is empty, or "not applicable" for internal or technical changes with no end user. | Warn | define | PRD |
| PER-05 | A feature that serves only a persona marked `role: non-target`, or conflicts with the needs of a primary persona, is called out in the gate message. | Warn | define, start | Intent gate |
| PER-06 | A persona with `evidence: hypothesis` is described as a hypothesis wherever it is used, never as a validated fact (INT labeling). | Warn | all skills | Each artifact |
| PER-07 | At the Outcome verdict, Wincraft proposes persona updates from what was learned (`insights.md` "Persona learnings"). The person approves each change; Wincraft never edits a persona file on its own. | Warn | operate | Outcome verdict |
| PER-08 | Persona files with personal data (real names, contact details) are not stored; use roles and pseudonyms (SEC-02). | Warn | all skills | On import |

## 5. How it shows at the gate

The Intent gate message adds one line to "Not checked" or to the risks:
- `Personas: P-01, P-02` when used.
- `Persona gap: none defined. Create files in product/personas/ so scope can name who it is for.` when empty.
- `Persona flag: R3 serves only P-04 (non-target).` when PER-05 fires.

## Setup: references and defaults

**Question (asked once, only when no persona files exist and an initiative is being framed):**
> I don't see any persona files in `product/personas/`. Personas help me name who each feature is for. Want to add some? I can give you a blank template for each one. I won't make them up. Or skip and I'll mark scope "unspecified".

Accept: add them (then read the files), **skip** (`status: skipped`, don't ask again), or **not applicable**.

```yaml
personas:
  status: unset        # configured | skipped | not_applicable | unset
  dir: product/personas/
```
