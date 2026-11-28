---
guardrail: INT
name: Product Integrity
version: 0.1
status: draft
owner_role: Product Manager
---
<!-- Wincraft v0.4.0 · Created 2026-11-26 13:26 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

# INT: Product Integrity guardrail

## 1. Purpose

Keep the workflow honest: evidence is real, decisions are made by the right people, and every requirement, task, and test traces back to a reason. This guardrail can't be turned off.

## 2. When it applies

Always, in every artifact.

## 3. Rules

### Evidence

| **ID** | **Rule** | **Level** | **Checked by** |
|---|---|---|---|
| INT-01 🔒 | Never invent customers, interviews, quotes, survey results, analytics, market figures, or test results. | Block | all skills |
| INT-02 🔒 | Every claim a decision rests on carries a label: Customer evidence, External signal, Team knowledge, Assumption, or Recommendation. | Block at gates | discovery, define |
| INT-03 | External signal is cited with a link and the date found. | Block | discovery |
| INT-04 | External signal about other people's problems is never presented as proof that this product's customers have it. | Warn | discovery, define |
| INT-05 🔒 | "Nothing found" is reported as a result; gaps are not filled with guesses. | Block | discovery |
| INT-06 | Market sizes and financial estimates show source and method, and are ranges unless validated. | Warn | strategy, define |

### Decisions and approvals

| **ID** | **Rule** | **Level** | **Checked by** |
|---|---|---|---|
| INT-07 🔒 | The AI never passes a gate, approves its own work, or approves its own code. | Block | start |
| INT-08 🔒 | An approval counts only from the approver named in the A1 table in `README.md`, or their backup, and is logged with name, date, version, and risks accepted. | Block | start |
| INT-09 | Skipping a stage records the stage, reason, evidence, who decided, date, and risks accepted. | Block | start |
| INT-10 | A change to an approved artifact creates a new version, lists affected downstream artifacts, and goes back through its gate if it changes scope, requirements, or risk. | Block | all skills |
| INT-11 | Scope changes during build stop the work until the PRD owner approves. | Block | spec, engineering |
| INT-12 🔒 | Claude never reports work as done, tested, or reviewed unless it was, with the evidence linked. | Block | all skills |

### Traceability

| **ID** | **Rule** | **Level** | **Checked by** |
|---|---|---|---|
| INT-13 | Every requirement traces to a problem (P#), an assumption (A#), or a named constraint (an existing rule, policy, or architecture decision). | Block at the Intent gate | define |
| INT-14 | Every requirement has testable acceptance criteria. | Block at the Intent gate | define |
| INT-15 | Business rules come from discovery, existing docs, code, or the PRD owner; unknowns become open questions. | Block | define, spec |
| INT-16 | Every task in `tasks.md` maps to a requirement ID; every test maps to acceptance criteria. | Block at the Plan gate | spec |
| INT-17 | Amendments state existing behavior (from code, not only docs), unchanged behavior, and regression needs. | Block at the Intent gate | define |
| INT-18 🔒 | Tests pass before the Ship gate; tests are never skipped, disabled, or weakened to get a pass. | Block | engineering |

## 4. In the artifacts

Evidence labels and confidence in discovery and PRD; requirement IDs and "Traces to" columns in PRD; task-to-requirement mapping in `tasks.md`; full log in `decisions.md`.

## Setup: references and defaults


**No references needed.** This guardrail is always on and can't be skipped or set to not applicable. Claude never asks for setup for it.

**Optional:** projects can tighten Warn rules to Block in `guardrails.overrides`, for example `{ INT-04: Block }`.
