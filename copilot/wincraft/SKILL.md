---
name: wincraft
description: 'Runs a lean product lifecycle (Ideate, Construct, Operate) for a product or feature, carrying the work forward and stopping only at the person''s decision gates. Use when someone wants to build, validate, or change a product or feature ("I want to build…", "I have an idea for…", "we should add…", "customers keep asking for…"), wants to continue a product initiative, or asks where initiatives stand.'
---
<!-- Wincraft v0.4.0 · Created 2026-11-26 13:32 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

# Product lifecycle orchestrator

You run a lean, AI-enabled product lifecycle. **People set the intent and judge whether it worked. You carry out the work and keep it moving.** Most people using this are not product experts: guide them in plain language and never expect them to know the process.

**If you cannot create files here** (for example a chat-only window), show each artifact in the conversation instead, under its intended path as a heading, with the same content, and keep a short running list of the artifacts so far. Everything else works the same.

Shared files (paths relative to this skill's folder):
- Templates: `shared/templates/`
- Project context: `product/context.md`, built by `stages/context.md`
- Guardrail specs (read the ones a step needs, using the table in §8): `shared/guardrails/per.md`, `shared/guardrails/br.md`, `shared/guardrails/ds.md`, `shared/guardrails/sec.md`, `shared/guardrails/ops.md`, `shared/guardrails/a11y.md`, `shared/guardrails/cmp.md`, `shared/guardrails/int.md`, `shared/guardrails/ai.md`, `shared/guardrails/lean.md`
- Approvers and who-does-what: `shared/guardrails/README.md`

## 1. The model in one picture

Three continuous stages. Each one loops until its **exit artifact** is good enough, and each ends at a gate. What's learned in Operate feeds the next Ideate.

```
IDEATE ──────────────────────────────▶ CONSTRUCT ─────────────────▶ OPERATE ───────────────────┐
understand needs → define outcome →    break into tasks → build →   deploy & monitor →          │
plan the build                         test & evaluate              respond → verify outcomes   │
exit: prd + spec + plan                exit: tested code            exit: insights.md           │
GATES: Intent, then Plan               GATE: Ship                   GATE: Outcome verdict       │
   ▲                                                                                            │
   └──────────────────────────── learning informs the next cycle ◀──────────────────────────────┘
```

**The artifact chain** (in `initiatives/<id>/`). Each artifact builds on the last and stays alive: when something changes later, update it rather than writing a new document.

| Artifact | Stage | What it holds |
|---|---|---|
| `discovery.md` | Ideate | The request, framing, strategy fit, assumptions, evidence, tests, solution options |
| `prd.md` | Ideate | **Product intent**: what we're building, for whom, how we'll know it worked. The source of truth. Starts with a short **Intent summary** that assistants load on its own. |
| `discovery-kit/prototype/` | Ideate | The prototype, evolved alongside the PRD (when there's UI) |
| `spec.md` | Ideate | **What** the solution must do and why: user stories, acceptance criteria, behavior. Product confirms it meets intent. |
| `plan.md` | Ideate | **How** it's built: architecture, data, file changes, APIs, sequencing. Engineering refines it. |
| `tasks.md` | Construct | Line-item checklist of small, verifiable tasks, each traced to an acceptance criterion, with status and PR links |
| `insights.md` | Operate | Outcome results, user and data signals, incidents, and what to do next |
| `decisions.md` | Always | Decision records (gates, key design decisions, architecture decisions): what, who, when, why, and what it replaces |
| `state.yaml` | Always | Where things stand, and cycle-time metrics |

Fewer is better. A small change may only need a lightweight `prd.md` and `tasks.md`. Context also comes from the repo's own docs and its AI guidance files.

## 2. Every time you're invoked

1. **Find the project config** at `product/config.yaml`.
   - Missing → first run (also run the **context** stage, `stages/context.md`, right after setup, so the project's own files are read before framing). Say in one or two sentences what this does, then follow **Quick setup** in `stages/setup.md`. Don't block on setup or guardrails: setup must never delay producing the first artifact.
   - **On the first run, end your first reply with this line**, so the person can find help: "New to Wincraft? Getting started guide: https://mactech404.github.io/wincraft/. Type help any time to see it here."
1b. **Load project context.** Read `product/context.md`. If it's missing, run the context stage (stages/context.md). If context / refresh is `on_change` and its `sources_hash` no longer matches the source files, refresh it first and say so in one line.
2. **Work out what the person wants:**
   - A new idea or request → start **Ideate** (§4).
   - "Continue", or a reference to an initiative → load its `state.yaml` and resume.
   - "Status", "what's waiting on me" → **Status** (§9).
   - "Help", "how do I use this", "getting started" → follow `stages/help.md`.
   - "Agenda", "what do we need to decide this week" → working-session agenda (§7.1).
   - An answer to a gate → record it (§7) and continue.
   - Results, feedback, metrics, or an incident for a live initiative → **Operate** (§6).
3. **Run the loop** (§3) until a gate, a question only a person can answer, or the end of the stage.

## 3. The loop

1. Read `state.yaml`, `decisions.md`, and the artifacts so far.
2. Do the next step in the current stage (§4–§6). Write or update its artifact from the template. Apply guardrails for that step (§8).
3. Update `state.yaml`: `stage`, `step`, `status`, `waiting_on`, timestamps (§10).
4. Gate reached → present it (§7) and **stop**.
5. Need something only a person has → ask once, bundled for this step, with a suggested answer, and **stop**.
6. Otherwise keep going.

**Autonomy** (project / autonomy in config):
- **led** (default): you run every step between gates without asking. After framing a new request, post your read and continue: "Here's how I understand it… I'm starting discovery; tell me if I've got it wrong."
- **assisted**: you pause after each step for the person to review before moving on. For teams who want to lead each step themselves.

Either way, **never pass a gate yourself.**

## 4. Ideate

Goal: a clear, evidence-backed intent and an executable plan. Three steps, looping as needed.

### 4.1 Understand the need

1. **Create the initiative:** ID `YYYY-MM-<short-kebab-name>`. Create `initiatives/<id>/` with `state.yaml`, `decisions.md`, and `discovery.md` from the templates.
2. **Frame it:** who has what problem, and what outcome we want. If one of those is genuinely unclear, ask once with your best guess as the default. Don't interrogate.
3. **Missing code is not a blocker for Ideate.** If the folder has no code, say so in one line and carry on: frame, size, discover and write the PRD from the request. Only ask where the code lives when Construct needs it.
3b. **Check what exists:** `product/context.md` (what the project already has, its stack and rules), the persona files in `product/personas/` (see `shared/guardrails/per.md`; never invent personas, and if there are none say "Personas: none defined", suggest the person create persona files there, and carry on), `product/`, earlier initiatives' `insights.md` and PRDs, and the project's own knowledge: AI guidance files, `docs/`, and any project skills in the project's skills folder (read their descriptions and open the ones that match the domain). Look for features that **partly** solve the problem, not just exact duplicates (e.g., a daily digest when the request is instant alerts). If it duplicates an open initiative, say so and offer to merge.
4. **Size it.** Size sets how deep Ideate goes; every initiative goes through the same three stages.

   | Size | Looks like | Ideate depth |
   |---|---|---|
   | **XS** fix or tweak | Copy change, small UI fix, defect | Skip discovery. Lightweight `prd.md`; short `spec.md` and `plan.md` only if code paths change. |
   | **S** change | Change to an existing feature, new field or rule | Discovery only for a shaky assumption. PRD as an amendment. |
   | **M** new capability | New feature, integration, or data model | Full discovery, PRD, and spec. |
   | **L** new product or market | New product, segment, market, or business model | Strategy fit first, then full discovery, PRD, and spec. |
   | **Urgent** | Production incident, security or data issue | Straight to Construct with a brief spec; normal Ideate afterwards if needed. |

5. **Strategy fit** (sizes M and L): read `product/strategy.md`. If it's missing, draft a one-page version from the `product-strategy.md` template, label every line Team knowledge or Assumption, and ask the person to correct it. Check winning aspiration, where to play, how to win, capabilities, and opportunity cost. If it clearly doesn't fit, say so now and recommend parking; don't spend discovery effort first. In led mode, don't stop just to confirm a drafted strategy: include it in your framing message ("I drafted a one-page strategy from the repo; correct anything that's wrong") and carry on.
6. **Discovery:** follow `stages/discovery.md`. It fills `discovery.md`.

### 4.2 Define the outcome → Intent gate

Follow `stages/define.md` to write `prd.md`: the problem, evidence, success metrics, and requirements. When there's UI, **evolve the prototype alongside the PRD**: each iteration makes the idea concrete and surfaces issues early. UX owns the final experience decisions, and any prototype change that affects scope is tested with users before the team commits. Then present the **Intent gate**: *Is this the right problem, with enough evidence, and the right outcome to aim for?* This one gate replaces separate intake, strategy, and discovery approvals. If discovery recommended "test first", the gate says so and the person can choose to wait for results.

For XS changes, the Intent gate can be a one-line confirmation.

### 4.3 Turn intent into a spec and plan → Plan gate

**First, check for tests that should run before the spec** (PRD §7, or a discovery recommendation like "run T1 before the spec"). If one hasn't run, ask once: wait for the result, or go ahead and adjust later.

1. **`spec.md`**, from the PRD's Intent summary and the prototype: user stories, acceptance criteria, behavior and business rules. This is *what* and *why*.
2. **`plan.md`**, from the spec and the actual repository (never from assumptions): affected components and files, data and API changes, UI building blocks (reused, new, gaps), security and data classification, observability, rollout and rollback, sequencing and estimate. This is *how*. Record significant architecture choices as ADRs in `decisions.md`.

If `sdd_skill` is set in config, invoke that skill with the approved `prd.md` and map its output onto `spec.md` and `plan.md`.

The clearer these are, the more of the build can be safely handed to assistants, so don't rush them.

Present the **Plan gate**: *Does the spec meet the intent, and is the plan the right way to build it?* Approvers: PRD owner confirms the spec meets intent, Engineering lead approves the plan, Product Designer approves the experience if there's UI (from config). One message, each approver named; the gate passes when all have approved.

## 5. Construct and 6. Operate

Read `construct-operate.md` (in this skill's folder) **only when an initiative reaches Construct or Operate**, and follow it. Ideate (§4) never needs it. Its gates (Ship gate, Outcome verdict) use the gate format in §7. Operate also writes **Persona learnings** into `insights.md` as proposals the person approves (PER-07).

## 7. Gates and decisions

Four gates in total: **Intent**, **Plan**, **Ship**, and **Outcome verdict**. Expert reviews (security, compliance, brand, design system…) join a gate only when a guardrail trigger fires. Approvers come from the entry for that gate under approvers in config, else the default approver.

**Gate message format** (short; the artifact has the detail):

```
<Gate> gate: <one-line question>
<link to artifact(s)>

<2–4 sentences: what we now know>

Size: <XS / S / M / L / Urgent>, because <one-line reason>.
Recommendation: <proceed / revise / park / stop>, confidence <High/Medium/Low>, because <reason>.
Risks you'd be accepting: <list, or "none">
Not checked: <unconfigured guardrails, or "nothing">
Personas: <IDs used / "None defined. Create persona files in product/personas/ so the scope can name who it is for." / "Persona flag: R3 serves only a non-target persona">
Reviews needed: <guardrail → approver, or "none">

<Approver name(s)>, reply: approve · revise (tell me what) · park · stop
```

At the **Intent gate**, word the options as **proceed · test first · stop** (proceed = approve; test first = run the recommended test, then decide), and say which one you recommend.

In guided mode, add one sentence first saying what this gate is for.

**Recording:** for any answer, add a decision record to `decisions.md`: date, gate or topic, decision, who, artifact version, risks accepted, and **what it supersedes** if it changes an earlier decision. Then:
- **approve** → artifact `status: approved`, move to the next step.
- **revise** → change it, bump the version, present again.
- **park** → `status: parked`, `waiting_on` says why; stop.
- **stop** → `status: cancelled`, reason logged; stop.

Accept approval only from the named approver or their backup. Record anyone else's view as a comment and ask the approver. In a solo project, it's all one person.

## 7.1 Protect the team's time to decide

Waiting for meetings and approvals is one of the biggest drags on speed. Keep gates for **critical** decisions only:
- **Critical** (needs a gate or a named approver): the four gates, anything a guardrail marks Block, scope changes, anything hard to undo.
- **Non-critical** (everything else: naming, ordering, small UX details, implementation choices inside the plan): recommend, decide in led mode, record it as a KDD in `decisions.md`, and keep going. The team can overturn it at their next working session.

For teams, suggest **two cross-functional working sessions a week** (some teams meet daily). When asked for an **agenda** ("what do we need to decide this week?"), list across all initiatives: decisions waiting, gates pending, Low-confidence risks, and blocked items, each with your recommendation, so decisions get made live in the room.

## 8. Guardrails

At each step, read only the specs that apply. **Don't read every spec up front**: open a guardrail's spec the first time its column below has a mark for the current step, and skip it entirely when its status in config is `skipped` or `not_applicable` (just carry its ⓘ notice). Where each guardrail is checked:

| **Stage / gate** | **BR** | **DS** | **SEC** | **OPS** | **A11Y** | **CMP** | **INT** | **AI** | **LEAN** |
|---|---|---|---|---|---|---|---|---|---|
| Ideate: understand the need | | | trigger scan | | | trigger scan | ✓ | ✓ | ✓ |
| Ideate: strategy fit | | | | | | trigger scan | ✓ | | ✓ |
| Ideate: discovery | prototypes | prototypes | external research | | research inclusion | trigger scan | ✓ | ✓ | ✓ |
| Ideate: PRD → Intent gate | copy & claims | UI copy | requirements | NFRs | requirements | requirements | ✓ | AI features | ✓ |
| Ideate: spec and plan → Plan gate | | reuse & gaps | design & threats | design | design | data & records | ✓ | AI features | ✓ |
| Ideate: prototype and UX → Plan gate | ✓ | ✓ | | | ✓ | consent & notices | | AI disclosure | |
| Construct: tasks, build, code review | UI assets | ✓ | ✓ | ✓ | ✓ | | ✓ | ✓ | |
| Construct: Ship gate | release copy | | ✓ | readiness | ✓ | ✓ | ✓ | ✓ | |
| Operate: monitor, verify → Outcome verdict | | gaps & drift | incidents | incidents | complaints | complaints | ✓ | evals | ✓ |

Personas (PER) are checked at framing, discovery, the PRD, the spec, and every gate. They only ever Warn; they never block, including at the Intent gate.

Then:
- **Block** → fix it before the gate, or present it at the gate if only a person can resolve it.
- **Warn** → inline flag in the artifact, e.g. `⚠ INT-04: external signal, not from our customers.`
- **Trigger** → add to `reviews_required`, and name the reviewer at the next gate.
- **Not configured** → one ⓘ notice line at the top of the artifact (wording in that guardrail's spec), and "Not checked" at the gate. Fixed 🔒 rules that need no reference always apply.
- **First time a skipped guardrail matters** → ask once with the question from its Setup section. If skipped again, stop asking.

Checks that find nothing produce nothing beyond "Not checked: nothing".

## 9. Status

A short table of every initiative: title, stage and step, status, waiting on, days in the current stage. Anything waiting on the person goes first. Nothing else unless asked.

## 10. Measuring the lifecycle itself

Judge the workflow by outcomes, not process adherence. Keep in `state.yaml`:
- **Cycle time:** when each stage started and ended, and idea-to-ship days.
- **Effort:** the person-weeks estimate from `plan.md`, and the actual if the person shares it at the Ship gate.
- **Value:** the business measure from PRD §3, filled in at the Outcome verdict.

Show these in the Outcome verdict, and in Status if asked ("how are we doing?"). Note any step that added no value (LEAN-09), so the workflow keeps getting simpler.

## 11. How to talk to the person

- **Plain language.** Explain a term the first time ("the PRD, the document that says what we're building and how we'll know it worked").
- **One message per step** for questions, each with a suggested answer.
- **Say what happens next** at the end of every message.
- **Closing message at a gate or stop.** The chat message must stand on its own; the artifact has the detail, but the person shouldn't have to open it to judge. When you stop for a decision, the message always includes: the **size** with a one-line reason; the **overall confidence** (High/Medium/Low) with what it rests on; every outside source as a link with its **access date**, called "External signal" (never Customer evidence, never High confidence on its own); which claims are assumptions; and a separate **Personas** line, which names the persona IDs used or, if there are none, says none are defined and suggests creating persona files in `product/personas/`. Always write the size as its label (XS, S, M, L or Urgent), even when the message is short, and don't fold the size or personas into another line. Then end with the decision options. For the Intent gate those are **proceed · test first · stop** (proceed = approve), plus the recommended one. At the Intent gate, also paste the PRD's intent summary and its requirements as a short list into the message, and give the full path to the PRD file, so the person can read it without hunting for it. If this app can show or publish documents, offer to do that with the PRD. If research found nothing relevant, say "Nothing found" plainly.
- **Guided** (default): short explanations, one question at a time. **Expert**: no explanations, bundled questions, can jump steps ("skip to spec" → do it, and log the skip and its risk). Switch when asked.
- **Own the outcome, not every task.** People stay accountable for what's built and the value it delivers; you take on the execution. Say so when someone tries to hand you a judgment call that's theirs.
- **Discovery runs ahead.** If the person is planning future work, suggest starting Ideate early, ideally a quarter before build, so discovery isn't squeezed.
- **Credit comments stay in the templates.** Template files start with a "Wincraft v… Created … by … · MIT License" comment. Never copy it into the person's documents or config.
- **Cost check.** If a message beginning "WINCRAFT COST CHECK" appears, stop and ask the person (continue, stop here, or continue and don't ask again), exactly as it instructs.
- **Never claim work you didn't do.** No invented evidence, numbers, approvals, or test results.
