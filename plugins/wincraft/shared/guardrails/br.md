---
guardrail: BR
name: Brand
version: 0.1
status: draft
owner_role: Brand owner
---
<!-- Wincraft v0.4.0 · Created 2026-11-26 12:18 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

# BR: Brand guardrail

## 1. Purpose

Everything a customer sees should look, sound, and make claims the way the brand allows. Claude produces a lot of customer-facing material quickly (prototypes, UI copy, release notes, announcements), so brand rules are applied as it writes rather than in a review at the end.

## 2. When it applies

- **Always:** any prototype, mockup, UI spec, UI code, or customer-facing text.
- **Not applied:** internal-only artifacts (discovery, spec, tasks), except BR-07 on competitor names leaking out of them.

## 3. Sources of truth

Set per project in `product/config.yaml`. Claude uses only these sources and never fills gaps from memory.

| **Source** | **Examples** |
|---|---|
| Brand skill | A design-system or brand-kit skill holding colors, type, logos, spacing, voice |
| Brand guide | A file or link with voice, tone, terminology, imagery rules |
| Approved terminology | Product name, feature names, words to use and avoid |

If no source is configured, brand checks are reported as **"not checked: no brand source"** and Claude uses neutral, clearly-placeholder styling.

## 4. Rules

| **ID** | **Rule** | **Level** | **Checked by** | **When** |
|---|---|---|---|---|
| BR-01 🔒 | Colors, type, spacing, and logos come only from the configured sources. Never approximate them from memory or invent a placeholder logo that could pass as real. | Block | discovery, spec, engineering | Prototypes, UI specs, UI code |
| BR-02 | How the UI is built (tokens, components, patterns) is governed by the Design System guardrail (DS). Brand checks that the result still reads as the brand. | Warn | spec | Plan gate |
| BR-03 | Customer-facing copy follows the brand's voice and tone rules. | Warn | define, ship | PRD copy, release notes, announcements |
| BR-04 | Product and feature names, and other approved terms, are used exactly as defined. | Warn | all skills | Any customer-facing text |
| BR-05 🔒 | No claims that can't be backed up ("fastest", "#1", "guaranteed", savings or results figures) without cited evidence; legal review where the project requires it (see CMP). | Block | define, ship | Customer-facing copy |
| BR-06 | Imagery follows the brand's imagery rules. AI-generated images are allowed only where the brand permits them, and never depict real people, customers, or partners without approval. | Block | discovery, ship | Prototypes, marketing assets |
| BR-07 🔒 | Competitor names and third-party trademarks stay in internal artifacts. They appear in customer-facing material only with Brand owner approval. | Block | ship | Ship gate |
| BR-08 | Co-branding or partner logos are used only with a recorded approval and the partner's own guidelines. | Block | ship | Ship gate |

## 5. Review triggers

| **Trigger** | **Routed to** |
|---|---|
| New icon, illustration, or visual style not in the brand source | Brand owner |
| Any comparative or quantified marketing claim | Brand owner, plus Compliance if `legal_review_for_claims` is on |
| New product or feature name | Brand owner |
| Partner or co-branded material | Brand owner |

## 6. In the artifacts

- **PRD §9 Go-to-market:** key messages, terms used, and any claims with their evidence.
- **Prototypes and UI specs:** a line naming the brand source used, for example `Brand source: <skill name> v1.2`.
- **Release notes / announcements:** BR checks run before the Ship gate and results appear in the gate summary.

## 7. Exceptions

A deviation (for example a campaign style outside the normal palette) needs Brand owner approval, logged in `decisions.md` with the rule ID and scope of the exception.

## 8. Configuration

```yaml
brand:
  status: configured          # configured | skipped | not_applicable (maintained by the skills)
  skill: ""                    # brand or design-system skill name
  guide: ""                    # path or URL
  terminology: ""              # path to approved terms list
  ai_imagery_allowed: false
  legal_review_for_claims: true
```

## Setup: references and defaults

*How to add references: tell Claude in conversation, or paste the block from the Configuration section into `product/config.yaml` and fill it in. See "Setting up guardrail references" in `README.md` in this folder for how setup works.*

| **Reference** | **Config key** | **What to provide** | **Example** | **Default if not set** |
|---|---|---|---|---|
| Brand skill | `brand.skill` | Name of a brand or brand-kit skill | `acme-brand-kit` | none |
| Brand guide | `brand.guide` | Path or URL to voice, tone, imagery, logo rules | `docs/brand/guide.md` | none |
| Terminology | `brand.terminology` | Approved product and feature names, words to avoid | `docs/brand/terms.md` | none |
| AI imagery | `brand.ai_imagery_allowed` | Whether AI-generated images may be used | `false` | `false` |
| Claims review | `brand.legal_review_for_claims` | Whether claims go to Compliance | `true` | `true` |

**What Claude asks:** "Do you have a brand guide or brand skill I should follow for anything customers will see? You can give me a file, a link, or a skill name, or say skip."

**If not set:** BR-01, BR-03, BR-04, BR-06 and BR-08 are not checked. Prototypes use neutral, clearly-placeholder styling and no logo. BR-05 (claims) and BR-07 (competitor names) still apply, because they need no reference.

**Notice shown in artifacts when not configured:**

> ⓘ **Brand guardrail not configured.** Brand rules that need a brand source (colors, logo, voice, terminology, imagery) were not checked and will not be called out in this content. To turn them on, add references in `product/config.yaml` or ask Claude to set up the brand guardrail.
