---
guardrail: DS
name: Design System
version: 0.1
status: draft
owner_role: Design system owner (or Product Designer)
---
<!-- Wincraft v0.4.0 · Created 2026-11-26 13:32 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

# DS: Design System guardrail

**Contents**

- 1\. Purpose
- 2\. When it applies
- 3\. Sources of truth
- 4\. Rules
- 5\. Review triggers
- 6\. In the artifacts
- 7\. Exceptions
- 8\. Configuration
- Setup: references and defaults


## 1. Purpose

Keep the product consistent, and fast to build, by using the design system first. Brand (BR) covers identity: logo, voice, claims. This guardrail covers how the UI is built: tokens, components, patterns, and how the system grows. Claude can generate UI very quickly, so without this guardrail it will happily create one-off buttons, colors, and layouts that slowly fork the product.

## 2. When it applies

- **Always:** any prototype, UI spec, or UI code.
- **Contribution rules (DS-09 onward):** when an initiative needs something the system doesn't have.

## 3. Sources of truth

Set per project. If none is configured, Claude reports **"not checked: no design system source"** and keeps new UI minimal and clearly provisional.

| **Source** | **Examples** |
|---|---|
| Design tokens | Color, type, spacing, radius, elevation, motion tokens (in code or a design-system skill) |
| Component library | The repo's shared UI components, with their props and variants |
| Pattern library | Approved layouts and flows: forms, tables, empty states, errors, navigation, onboarding |
| Design files | Figma or similar library, when linked |
| Usage docs | When to use which component, do's and don'ts |

## 4. Rules

### Use

| **ID** | **Rule** | **Level** | **Checked by** | **When** |
|---|---|---|---|---|
| DS-01 🔒 | Styles use design tokens only. No hard-coded colors, font sizes, spacing, radii, or shadows. | Block | engineering, code review | PR |
| DS-02 | Existing components are used before anything new is built. Claude searches the library first and lists what it reused in `plan.md`. | Block at the Plan gate | spec | Plan gate |
| DS-03 | Components are used as documented: supported variants and props only; no overriding internal styles to make them look different. | Block | engineering, code review | PR |
| DS-04 | Screens follow the approved patterns for common situations (forms, validation and errors, empty and loading states, tables, confirmations, navigation). | Warn | discovery, spec | discovery prototypes, Plan gate |
| DS-05 | Prototypes are built from the real components or tokens where possible, so what is tested is what ships. | Warn | discovery | Intent gate |
| DS-06 | Every new screen covers its states: default, loading, empty, error, success, disabled, and long or missing content. | Warn at the Plan gate | spec | Plan gate |
| DS-07 | Layouts follow the system's breakpoints and grid; new UI works at all supported screen sizes. | Warn | spec, engineering | Plan gate, PR |
| DS-08 | UI copy in components follows the system's content guidelines (button labels, error message shape, capitalization), together with BR-03. | Warn | define, engineering | Intent gate, PR |

### Contribution

| **ID** | **Rule** | **Level** | **Checked by** | **When** |
|---|---|---|---|---|
| DS-09 | A need the system doesn't meet is raised as a **gap** in `plan.md`: what's missing, why existing parts don't fit, and the proposed addition. | Block at the Plan gate | spec | Plan gate |
| DS-10 | New components or variants are built to the system's standards (tokens, accessibility per A11Y, documentation, tests) and contributed back, not left inside the feature. | Block | engineering | PR |
| DS-11 | A one-off ("detached") component is allowed only with Design system owner approval, a reason, and a follow-up to fold it back or remove it. | Block | spec | Plan gate |
| DS-12 | Changes to shared tokens or components list every product area affected and get Design system owner approval. | Block | engineering | PR |
| DS-13 | Deprecated components are not used in new work; Claude suggests the replacement. | Warn | engineering | PR |

### Health

| **ID** | **Rule** | **Level** | **Checked by** | **When** |
|---|---|---|---|---|
| DS-14 | Claude reports design-system drift in touched files (hard-coded values, detached components) at code review, without fixing unrelated code unless asked. | Warn | code review | PR |
| DS-15 | The Outcome verdict notes gaps found and contributions made, as input to the design system roadmap. | Warn | operate | Outcome verdict |

## 5. Review triggers

| **Trigger** | **Routed to** |
|---|---|
| New component, variant, or pattern | Design system owner |
| Change to a shared token or component | Design system owner |
| One-off / detached component | Design system owner (exception) |
| New screen layout not covered by patterns | Product Designer (Plan gate) |

## 6. In the artifacts

- **Prototypes / UI specs:** the design-system version used, components reused, and gaps.
- **Plan:** a "UI building blocks" table: reused components, new components, token changes, gaps (DS-09).
- **Code review:** DS-01/03 results and drift notes.
- **Plan gate summary:** state coverage and any exceptions.

## 7. Exceptions

The Design system owner approves one-offs and shared changes, logged in `decisions.md` with a follow-up date.

## 8. Configuration

```yaml
design_system:
  status: configured          # configured | skipped | not_applicable (maintained by the skills)
  skill: ""            # design-system skill name, if any
  tokens: ""           # path to tokens in the repo
  components: ""       # path to component library
  patterns: ""         # path or URL to pattern docs
  design_files: ""     # e.g., Figma library link
  lint: ""             # e.g., a stylelint/eslint rule set that flags hard-coded values
```

## Setup: references and defaults

*How to add references: tell Claude in conversation, or paste the block from the Configuration section into `product/config.yaml` and fill it in. See "Setting up guardrail references" in `README.md` in this folder for how setup works.*

| **Reference** | **Config key** | **What to provide** | **Example** | **Default if not set** |
|---|---|---|---|---|
| Design-system skill | `design_system.skill` | Skill holding tokens and component guidance | `acme-design-system` | none |
| Tokens | `design_system.tokens` | Path to token files | `src/styles/tokens.css` | Offered from repo if found |
| Components | `design_system.components` | Path to shared component library | `src/components/ui/` | Offered from repo if found |
| Patterns | `design_system.patterns` | Path or URL to pattern docs | `docs/patterns/` | none |
| Design files | `design_system.design_files` | Design library link | Figma library URL | none |
| Lint | `design_system.lint` | Rule set that flags hard-coded values | `stylelint-config-acme` | none |

**What Claude asks:** "Is there a design system I should build UI from? I found [detected path], should I use it? Or give me a skill name, path, or link, or say skip."

**If not set:** DS-01 to DS-15 are not checked. Claude keeps new UI minimal, labels it provisional, and lists the components it created in `plan.md` so they can be folded into a design system later.

**Notice shown in artifacts when not configured:**

> ⓘ **Design system guardrail not configured.** Design system rules (tokens, components, patterns, contribution) were not checked and will not be called out in this content. To turn them on, add references in `product/config.yaml` or ask Claude to set up the design system guardrail.
