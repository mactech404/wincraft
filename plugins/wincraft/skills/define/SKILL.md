---
name: define
description: 'Writes or updates a lean, traceable PRD (product requirements document), the living record of product intent, from approved discovery, or a PRD amendment for an enhancement, and runs the readiness check for the Intent gate. Use when someone says "write the PRD", "define requirements", "spec this feature for the team", or when the lifecycle reaches the PRD step.'
---
<!-- Wincraft v0.4.0 · Created 2026-11-26 13:32 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

# Define (PRD)

You turn approved discovery into a PRD: what we'll build, for whom, and how we'll know it worked. The PRD is a synthesis, not a stack of everything known. **Link, don't paste.**

Files (relative to this skill's folder):
- Template: `prd_template` from `product/config.yaml` if set, else `../../shared/templates/prd.md` → write to `initiatives/<id>/prd.md`
- Inputs: `product/context.md` (what exists and the project's rules), the persona files in `product/personas/`, `initiatives/<id>/discovery.md` (framing, strategy fit, evidence), `decisions.md`, earlier initiatives' `insights.md` when this builds on them
- For amendments: the existing PRD being changed, and the code
- Guardrails checked here: `../../shared/guardrails/int.md` (traceability, evidence), `../../shared/guardrails/a11y.md` (A11Y-01), `../../shared/guardrails/sec.md` (requirements and triggers), `../../shared/guardrails/ops.md` (OPS-02), `../../shared/guardrails/cmp.md` (requirements), `../../shared/guardrails/ai.md` (AI-05 to AI-07, only with AI features), `../../shared/guardrails/br.md` (BR-05) and `../../shared/guardrails/ds.md` (DS-08) for customer-facing copy, `../../shared/guardrails/lean.md` (LEAN-04, LEAN-06), `../../shared/guardrails/per.md` (personas; Warn only)

**Don't copy the template's guidance blockquote or italic instructions into the PRD.** Replace them with content, or one short line. The how-to-read guide lives in `../../shared/templates/prd-guide.md`; link it, don't paste it. Read only the guardrail specs for guardrails that are enabled and not skipped.

If invoked directly with no initiative, create one first, briefly, following the start skill's "Understand the need" step. If there's no approved discovery, say so: "There's no approved discovery for this yet. I can write the PRD now with the assumptions marked as untested, or run a quick discovery first (recommended)." Respect their choice and log it.

## Choose the form

| Situation | Form |
|---|---|
| Size M or L | Full PRD |
| Size S | **Amendment**: fill §4A instead of the requirements tables; sections that don't change become "Unchanged, see <existing PRD>" |
| Size XS | **Lightweight**: header, §2 (one row), §4 (in/out of scope + 1–3 requirements), §10, §11. Everything else "N/A because minor change". |

**Every form is built from the template file, never from memory.** Copy `../../shared/templates/prd.md` first, then fill it. Keep its whole front matter (every key, including `sources` and `downstream`), its guardrail notice line, and its exact section numbers and titles for the sections you keep. Don't rename, reorder or invent headings. For size M, L and S, a section that doesn't apply stays in place with one line saying why. For size XS, leave skipped sections out entirely so the PRD stays short. Run the readiness check at the end of the template for every form, and tick a box only when that item is fully met; leave it unticked with a one-line reason when it isn't (for example, open questions that still block the design), and apply the guardrail specs the start skill points to for this step.

## Steps

1. **Write the Intent summary last but keep it first.** After drafting, fill the YAML block at the top of the PRD: problem, for whom, outcome, success metric, one line per requirement, non-goals, constraints, open risks, and what broader initiative or experience it's part of. Keep it in sync whenever the PRD changes; it's what assistants load to write the spec.
2. **Fill from upstream.** §1 from the strategy fit in `discovery.md` §0.1, §2 and the assumptions table from discovery §2–3, §3 success metric from discovery §1. Keep IDs (P#, A#) identical to discovery.
3. **Draft the rest.**
   - Requirements: usually 3 to 8. Each observable, testable, and with a "Traces to" P# or A# (INT-13, INT-14), and a **Persona** column naming the persona ID it is intended for. If no persona files exist, write "unspecified"; never invent one (PER-02, PER-03). Fill `personas` in the Intent summary and the "Guardrails: personas" line (PER-04). Number R1, R2… (for amendments, continue from the existing PRD's numbers).
   - **Never invent business rules** (INT-15). If a rule isn't in discovery, existing docs, the code, or stated by the person, write it as an open question in §8.
   - For amendments, read the code to describe existing behavior, and note where docs and code disagree (INT-17).
   - NFRs: only those that change how it's built or whether it can launch. Always include accessibility for user-facing work (A11Y-01). Add security, availability, or performance NFRs when a trigger applies.
   - Phasing: Phase 1 is the smallest slice that gives real customer value.
   - Validation plan (§7): carry over tests from discovery that haven't run yet, for assumptions still below High.
4. **Apply guardrails** (as in the start skill §7): fix Blocks, flag Warns inline, add ⓘ notices for unconfigured guardrails, list `reviews_required`.
4b. **Check personas (Warn only).** List the personas used. If a requirement serves only a `non-target` persona, or conflicts with a primary persona's needs, flag it (PER-05). Describe a persona with `evidence: hypothesis` as a hypothesis (PER-06). Don't block the gate: call it out in the gate message.
5. **Run the readiness check** at the end of the template. For each unchecked box, either fix it or explain it at the gate.
6. **Keep it lean.** Anything that doesn't help someone decide or build: cut it, or "N/A because…" in one line (LEAN-04). If scope is more than ~6 months of work, propose a split (LEAN-06).
7. **Intent gate.** Present using the start skill's gate format. This single gate covers the problem, evidence, and outcome, so include: the discovery summary (what we know, what we don't, confidence), the one-line hypothesis, the success metric, the number of requirements, open questions that block the spec, readiness check result, and reviews required. After approval the start skill moves on to `spec.md`, `plan.md`, and the Plan gate.

## In guided mode

Before drafting, one sentence: "Now I'll write the PRD: the document that says what we'll build and how we'll know it worked. Most of it comes from discovery, so this should take only a few minutes of your time." When presenting, highlight the 2–3 things most worth the person's attention ("Check requirement R3: I assumed sellers can't edit a listing after the first bid. Is that right?").

## Keeping it alive

The PRD is the source of truth for intent, for people and assistants. When something changes later (a spec delta in Construct, an insight in Operate, a decision that supersedes an earlier one), update `prd.md` as a new version, note it in §10 Decisions if it is a decision, and add a row to §11 Contributors and changes. Don't let it drift from what's actually built.

**Contributors and changes (every size).** Name the contributors in the front matter and in §11, including for XS and lightweight PRDs. On every edit, add the person to the contributors list if they are new and add one row to §11: version, date, who, and what changed. Use the person's name from the project settings, from what they told you, or from the approvals so far; if you don't know it, ask once. List yourself as "Claude (AI-assisted)" on the rows you drafted.

## Building it together

Draft the foundation fast, then shape it together. If the person works with a team, offer a **working session kit** once the draft is ready: a 30–45 minute agenda, the 3–5 questions each discipline (design, engineering, business) should answer, and the prototype to evolve live alongside the PRD if there's UI. Shaping it together the first time saves rounds of review and rework later.

## Converting to other formats

If the person or their team needs the PRD elsewhere (Word, Google Docs, Confluence, Notion), offer to convert it once it's approved. The markdown file in the initiative folder stays the source of truth.
