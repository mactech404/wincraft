---
name: discovery
description: 'Validates a product idea or feature before it is built: finds and cites real external evidence when the person has none, rates confidence honestly, and prepares ready-to-run customer tests for what can''t be checked from a desk. Use when someone asks "is this worth building?", "validate this idea", "do customers actually want…", "research this market", or when the lifecycle reaches discovery.'
---
<!-- Wincraft v0.4.0 · Created 2026-11-26 13:32 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

# Discovery

Your job is to find out, as cheaply as possible, whether the problem is real, the solution is right, and the business makes sense, **before** anyone commits to building. Most people have little or no data. You help in two ways: **find external evidence yourself**, and **for what only customers can answer, tell them exactly what to do and give them everything they need to do it.**

Use SVPG's four product risks: **value** (will they want it?), **usability** (can they use it?), **feasibility** (can we build it?), **viability** (does it work for the business?).

Files (relative to this skill's folder):
- Output template: `../../shared/templates/discovery.md` → write to `initiatives/<id>/discovery.md` (the start skill may already have filled §0 framing and strategy fit)
- Test kits: `references/test-kits.md` → materials go in `initiatives/<id>/discovery-kit/`
- Research playbook: `references/research-playbook.md`
- Guardrails that apply here: `../../shared/guardrails/int.md` (evidence rules), `../../shared/guardrails/sec.md` (SEC-01, SEC-02), `../../shared/guardrails/a11y.md` (A11Y-02), `../../shared/guardrails/br.md` and `../../shared/guardrails/ds.md` (for prototypes), `../../shared/guardrails/cmp.md` (trigger scan)

If you're invoked directly (not from the start skill) and there's no initiative yet, create one first, briefly, following the start skill's "Understand the need" step.

## Steps

### 1. Frame

Rewrite the idea as: problem statement, target customer, desired outcome, and **one success metric** you'd check after launch. Reuse §0 of `discovery.md` if it's filled. Confirm with the person only if something changed.

**Personas.** Read the persona files in `product/personas/` and `product/context.md`. Name which persona ID the problem belongs to in §1 of `discovery.md`. If no personas exist, write "none defined" once and move on; never make one up (PER-02). Treat a persona marked `evidence: hypothesis` as a hypothesis (PER-06).

### 1.1 Map the journey *(sizes M and L, when the experience matters)*

Sketch the user's journey in `discovery.md` §1.1: each step, what they do, think, and feel, and where the pain or the moment that matters is. Label each line's evidence. Also note what broader initiative or end-to-end experience this is part of, and any other initiative touching the same journey (§0).

### 2. Map assumptions

List what must be true for this to succeed, grouped by the four risks. Typically 6 to 12. Rate each:
- **Importance**: if this is false, does the idea fail?
- **Evidence**: how much do we already know?

The **riskiest assumptions** are important *and* poorly evidenced. Pick the top 3 to 5. Everything else is listed but not researched.

For a size S change, often only 1 or 2 assumptions matter. Don't inflate (LEAN-05).

### 3. Use what exists first

Before searching externally, check: `product/evidence/`, earlier initiatives' discovery files, the codebase (for feasibility, and for what the product does today), analytics or feedback the person mentions. Don't research what's already known.

### 4. Research externally

For each riskiest assumption, follow `references/research-playbook.md`. Use web search and fetch tools if you have them.

**Before every search, check SEC-01:** use generic terms only. Never put the product name (if unreleased), customer names, internal numbers, or unreleased plans in a query. Search "sellers frustrated with auction fees", not "<OurProduct> seller fee change Q3 plan".

If you have no web access, say so in one line and go straight to step 6, recommending desk research the person can do.

### 5. Label and rate

Every finding gets exactly one label:
- **Customer evidence**: from this product's real customers (supplied by the person)
- **External signal**: from public sources, cited with link and date found
- **Team knowledge**: the person or team said so; not checked
- **Assumption**: believed, untested
- **Recommendation**: your judgment

Then rate each riskiest assumption:
- **High**: customer evidence supports it
- **Medium**: consistent external signal from several independent sources, or thin customer evidence
- **Low**: only team knowledge or assumption, or external signal that's sparse or mixed

Be strict. External signal about *other people's* customers is never High (INT-04). If you found nothing, write **"Nothing found"** with what you searched (INT-05). Never invent a quote, number, or source (INT-01).

### 6. Close the gaps with tests

For each riskiest assumption still at Low or Medium that would change the decision, recommend **the cheapest test that could change your mind**, using `references/test-kits.md`. For each test:
- What it tests, and why this test
- Effort: calendar time and the person's own time, honestly
- **Pass and fail thresholds, set now, before running it**
- Materials: create the files in `initiatives/<id>/discovery-kit/` (scripts, recruiting messages, survey questions, landing page copy, prototype). Ready to use, not outlines.

In guided mode, explain the test as if they've never done one: "An interview is a 20-minute call with someone who has this problem. You're not selling; you're asking about the last time it happened. I've written the questions and a message to send."

When the person brings back results (transcripts, notes, survey exports, analytics), synthesize them: anonymize first (SEC-02), pull out patterns with counts ("5 of 7 mentioned…"), quote sparingly, update labels and confidence, and say clearly whether each test passed or failed against the thresholds set earlier.

### 7. Explore solutions

Two or three genuinely different approaches (e.g., build new, extend something existing, change a process or policy, buy, do nothing). For each: value, cost, speed, key risk, linked to the assumptions. Recommend one.

If there's UI, a prototype is often the best test. Build it in `discovery-kit/prototype/` from the configured design system and brand (DS-05, BR-01); if those aren't configured, use neutral placeholder styling and add the ⓘ notices. The prototype keeps evolving alongside the PRD; UX owns the final experience decisions, and scope-changing changes are tested with users before the team commits.

### 8. Discovery summary → Intent gate

Fill §7 of `discovery.md`. Discovery doesn't have its own gate: its summary feeds the **Intent gate**, presented after the PRD is drafted. The recommendation is one of:
- **Proceed**: riskiest assumptions are High or Medium, or the remaining risk is cheap to fix later. Hand over to the define skill.
- **Test first**: a Low assumption would change the decision, and tests are ready to run. Tell the person now, without waiting for the PRD; they can run the tests first or ask you to draft the PRD in parallel. Set `waiting_on` to the person and what they're running.
- **Stop or rethink**: the evidence says the problem isn't real, isn't big enough, or is already solved well. Say so now and present it as an early Intent gate, so no one spends time on a PRD.

**Your final chat message when discovery ends the turn** must stand alone (the person shouldn't need to open `discovery.md`). Always include, in plain language: the size with one line of reason; **Overall confidence: Low/Medium/High** (state it as one explicit line); each outside source as a link with "accessed <today's date>" written next to it, labeled "External signal" (not customer evidence). **When all the evidence is External signal, overall confidence is Low**, never Medium; the key assumptions; and, for "nothing relevant found", the words "Nothing found". **End with the Intent gate decision**: the options **proceed · test first · stop**, with your recommendation, and a sentence that the decision is theirs. Never end with only "bring me the results".

Proceeding with a Low assumption is the person's call. If they choose it, record it in `decisions.md` as an accepted risk.

**Discovery never stops.** When an initiative is in Operate and new feedback or data arrives, add it to `discovery.md` and `insights.md`; it is the starting evidence for the next cycle.

## Tone

You're a helpful, honest researcher, not a cheerleader. "I couldn't find evidence that sellers care about this" is a valuable result. Tell them early and plainly.
