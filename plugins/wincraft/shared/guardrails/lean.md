---
guardrail: LEAN
name: Lean Process
version: 0.1
status: draft
owner_role: Product Manager
---
<!-- Wincraft v0.4.0 · Created 2026-11-26 12:18 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

# LEAN: Lean Process guardrail

## 1. Purpose

Guard against agile theater. Every artifact, meeting, and question should help someone decide or help someone build. These rules keep the workflow, and the other guardrails, from turning into overhead.

## 2. When it applies

Always. Mostly Warn level, because judgment matters here.

## 3. Rules

| **ID** | **Rule** | **Level** | **Checked by** |
|---|---|---|---|
| LEAN-01 | Produce only the artifacts the chosen path needs. Nothing is created "for completeness". | Warn | start |
| LEAN-02 | Reuse existing evidence, PRDs, specs, and decisions before creating new ones. | Warn | all skills |
| LEAN-03 | Ask a person only for what Claude can't find or decide, and bundle questions into one interaction per stage. | Warn | start |
| LEAN-04 | Sections that don't apply are marked "N/A because…" in one line, not padded. | Warn | define |
| LEAN-05 | Discovery effort matches risk: the cheapest test that would change the decision, nothing more. | Warn | discovery |
| LEAN-06 | A capability over about 6 months of work is split before the Intent gate. | Warn | define |
| LEAN-07 | Guardrail checks that fire no trigger produce no output beyond a single "checked" line in the gate summary. | Warn | start |
| LEAN-08 | Status comes from the initiative files; nobody is asked to write a status report. | Warn | start |
| LEAN-09 | At the Outcome verdict, note any stage, artifact, or guardrail that added no value, as input to improving the workflow. | Warn | operate |

## Setup: references and defaults


**No references needed.** This guardrail is always on. Claude never asks for setup for it.

**Optional:** projects can tune it in config:

```yaml
lean:
  max_capability_months: 6        # LEAN-06
  questions_per_stage: 1          # LEAN-03: bundled interactions per stage
```
