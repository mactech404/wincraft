---
initiative_id: [id]
artifact: spec
version: 1
status: [draft | in_review | approved | superseded]
updated: [YYYY-MM-DD]
ai_generated: true
reviewed_by: [PRD owner]
sources:
  prd: prd.md (v[ ])
  prototype: [link, if any]
guardrails_checked: [YYYY-MM-DD]
open_flags: []
reviews_required: []
guardrails_not_configured: []
---
<!-- Wincraft v0.4.0 · Created 2026-11-26 13:26 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License · Wincraft file credit: do not copy this comment into generated documents -->

# Spec: [Initiative title]

*What the solution must do, and why, precise enough for an assistant to build and test against. Written from the approved `prd.md` (its Intent summary) and the prototype. How it's built lives in `plan.md`. The PRD owner confirms this spec meets the intent before build starts. Living: production changes come back here as spec deltas (§6).*

## 1. Summary

[Two or three sentences: what changes for users, and which requirements (R#) this covers.]

## 2. User stories and acceptance criteria

| **ID** | **As a… I want… so that…** | **Persona** | **Requirement** | **Acceptance criteria (Given / When / Then)** |
|---|---|---|---|---|
| S1 | [ ] | [P-01, or "unspecified"] | R1 | [Given…, when…, then…] |

## 3. Behavior and business rules

[Rules, states, and edge cases, each tied to an R#. Unknown rules are open questions in §7, never invented (INT-15).]

| **Rule** | **Applies to** | **Source** |
|---|---|---|
| [ ] | [S#, R#] | [Discovery / existing docs / code / PRD owner] |

## 4. Experience *(if there's UI)*

- **Prototype:** [link]. UX owns the final experience decisions.
- **Screens and states:** [screen → default, loading, empty, error, success]
- **Copy:** [key strings, following the brand's voice rules]
- **Accessibility:** [standard, plus anything specific to this UI]

## 5. Out of scope

[Carried from PRD §4, plus anything decided since.]

## 6. Spec deltas

*What changed during build or in production versus this spec. Added in Construct and Operate; each links to its decision record.*

| **Date** | **Change** | **Why** | **Decision** |
|---|---|---|---|
| [ ] | [ ] | [ ] | [KDD-# / ADR-#] |

## 7. Open questions

- [ ]
