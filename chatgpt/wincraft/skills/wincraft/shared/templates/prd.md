---
# Front matter is read and updated by the Wincraft skills. Keep it in sync with the initiative's state.yaml.
initiative_id: [YYYY-MM-short-name]
artifact: prd
prd_type: [full | amendment | lightweight]   # by size: M/L full, S amendment, XS lightweight
version: 0.1
status: [draft | in_review | approved | superseded]
owner: [Name]
approvers: [Names, from product/config.yaml]
contributors: [Names of everyone who has written, edited or reviewed this PRD, with Claude listed as "Claude (AI-assisted)"]
created: [YYYY-MM-DD]
updated: [YYYY-MM-DD]
sources:                              # upstream artifacts this PRD is built from
  discovery: discovery.md
  amends: [path to the existing PRD, amendments only]
downstream:
  spec: spec.md
  plan: plan.md
  tasks: tasks.md
guardrails_checked: [YYYY-MM-DD]
open_flags: []                        # rule IDs with open Warns, e.g. [INT-04]
reviews_required: []                  # e.g. [SEC, CMP]
guardrails_not_configured: []         # e.g. [BR, DS]; each gets a notice line below the title
personas_used: []                     # persona IDs from product/personas/, or [] when none are defined
---
<!-- Wincraft v0.4.0 · Created 2026-11-27 18:19 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License · Wincraft file credit: do not copy this comment into generated documents -->

# Product Requirements Document: *[Capability name]*

**Contents**

- Intent summary
- 1. Strategic Alignment
- 2. Problem & Evidence
- 3. Hypothesis, Outcomes & Measures
- 4. Capability Definition
- 5. Phasing & Value Slices
- 6. Dependencies & Enablers
- 7. Validation & Experimentation Plan
- 8. Risks & Open Questions
- 9. Launch, Adoption & Results
- 10. Decisions
- 11. Contributors and changes
- PRD readiness check (Intent gate)


## Intent summary

*The assistant-readable core of this PRD, kept short so it can be loaded on its own when writing the spec (the role an `intent.md` plays). The define skill keeps it in sync with the sections below.*

```yaml
problem: ""            # P1 in one sentence
for_whom: ""           # target customer
outcome: ""            # what changes if it works
success_metric: ""     # metric, baseline, target
requirements: []       # R1..Rn, one line each
non_goals: []
constraints: []        # rules, policies, architecture decisions that bound the solution
open_risks: []         # A# still below High confidence
part_of: ""            # the broader initiative or end-to-end experience this serves
personas: []           # persona IDs this serves, or "(none defined)" / "not applicable"
```

**Guardrails: personas.** *Personas used: [P-01, P-02 / (none defined) / not applicable]. Source: `product/personas/`. If none are defined, scope below is marked "unspecified" and the Intent gate calls it out; it does not block.*

*[One ⓘ notice line per guardrail in `guardrails_not_configured`, added by the define skill. Delete this placeholder if all guardrails are configured.]*

> *How to read this PRD: see the plugin's `prd-guide.md`. In short: it is generated from approved discovery; link, don't paste; label every claim; keep it right-sized and alive.*

**Capability details**

| | | |
|---|---|---|
| Capability: *[Name]* | Initiative: *[Initiative ID + link to folder]* | Strategy pillar / product area: *[ ]* |
| PRD owner: *[Name]* | Design / Eng leads: *[Names, or "same person"]* | Business partner: *[Name or N/A]* |
| Size: *[XS / S / M / L / Urgent]* | Target start: *[Quarter or date]* | **Target delivery:** *[Month, year]* |
| **Key links:** Discovery *[discovery.md]* · Design / prototype *[ ]* · Spec *[spec.md]* · Plan *[plan.md]* · Security / privacy / accessibility reviews *[ ]* | | |

---

## 1. Strategic Alignment

*Source: `discovery.md` §0.1 (strategy fit). Connect the capability to the strategy. Don't restate the strategy.*

| | |
|---|---|
| **Winning aspiration** | *[The longer-term customer and business outcome that would set this product apart. From `product/strategy.md`.]* |
| **Where we play** | *[The customer segment, market, or channel this capability serves.]* |
| **How we win** | *[What makes this a better choice than alternatives for that customer.]* |
| **Capability objective (3–6 mos)** | *[What meaningful outcome or new ability this capability delivers, and how it moves the strategy forward.]* |
| **Winning bar** | *[When relevant: who sets the bar today, and what winning (not just progress) looks like.]* |
| **Why now** | *[Forcing function, market window, dependency, or cost of waiting.]* |

## 2. Problem & Evidence

*Source: `discovery.md`. One to three problems that materially drive this capability. A good problem is a gap between the current and desired outcome, not a missing feature.*

| **ID** | **User / segment + reach** | **Problem (current vs. desired outcome)** | **Root cause** | **Evidence** | **Label · confidence** |
|---|---|---|---|---|---|
| **P1** | *[Who is affected, how many]* | *[What is hard or broken today]* | *[What is actually driving it]* | *[Data, research, frequency, severity, with links]* | *[e.g., Customer evidence · High]* |
| **P2** | *[ ]* | *[ ]* | *[ ]* | *[ ]* | *[ ]* |

**Riskiest assumptions carried forward** *Copied from discovery. Anything still at Low confidence was accepted as a risk at the discovery gate; see section 10.*

| **ID** | **Assumption** | **Risk type** | **Confidence** | **How it will be resolved** |
|---|---|---|---|---|
| **A1** | *[ ]* | *[Value / Usability / Feasibility / Viability]* | *[High / Medium / Low]* | *[Already validated, or test in section 7]* |

## 3. Hypothesis, Outcomes & Measures

*Define success before solution detail. the outcome review will check these after launch.*

| | |
|---|---|
| **Hypothesis** | *[If we enable X for user Y, then outcome Z improves, because (evidence / causal logic, citing P# and A#).]* |

**Business outcome** *Most capabilities should show some business impact. If not, say "N/A because…".*

| **Measure** | **Value driver & key assumptions** | **Baseline** | **Expected change (range)** | **Validated by** |
|---|---|---|---|---|
| **Revenue** | *[e.g., new reach × conversion × order value]* | *[ ]* | *[ ]* | *[Name, or "not yet"]* |
| **Cost / efficiency** | *[e.g., fewer manual steps × cost per step]* | *[ ]* | *[ ]* | *[ ]* |

**Product measures** *Pick the lenses that apply. You can have more than one metric per row, or skip a row.*

| **Lens** | **Metric** | **Baseline** | **Target** | **Source** |
|---|---|---|---|---|
| **Happiness** | *[Satisfaction, ease, trust, sentiment]* | *[ ]* | *[ ]* | *[ ]* |
| **Engagement & adoption** | *[Are target users adopting it as intended (% of population), and how often or deeply do they use it?]* | *[ ]* | *[ ]* | *[ ]* |
| **Accuracy** | *[When relevant: correctness of predictions, recommendations, or AI output]* | *[ ]* | *[ ]* | *[ ]* |
| **Value** | *[Time, throughput, or capacity gained beyond revenue and cost]* | *[ ]* | *[ ]* | *[ ]* |
| **Unintended consequences** | *[What could go wrong that we should watch]* | *[ ]* | *[ ]* | *[ ]* |

| | |
|---|---|
| **Measurement gaps** | *[Which measures above can't be measured today? What must be instrumented or collected, and who owns it?]* |

## 4. Capability Definition

*Define the capability at the level of experience and outcomes. Use 4A instead of the requirements tables for an amendment.*

| **In scope** | **Out of scope / non-goals** |
|---|---|
| *[Problems, users, and use cases this capability is responsible for. Not a feature list.]* | *[What we are deliberately not solving now. Your best defense against scope creep.]* |

| | |
|---|---|
| **Solution options and chosen approach** | *[Source: `discovery.md` §5. The 2–3 genuinely different approaches explored (e.g., build new, extend existing, change a process, buy, do nothing) and why this one wins on value, cost, and speed.]* |
| **Sizing** | *[Person-weeks when known; t-shirt size (S/M/L/XL) when not. Refined in `plan.md`.]* |

**Functional requirements** *Usually 3 to 8. Observable behavior, business rules, and constraints, each testable. Every requirement traces to a problem, an assumption, or a named constraint. The define skill never invents business rules; anything not backed by discovery or the owner is listed as an open question instead.*

| **ID** | **Requirement** | **Persona** | **Traces to** | **Acceptance criteria / AI evals (go / no-go)** |
|---|---|---|---|---|
| **R1** | *[What must be true for the experience or system]* | *[P-01, or "unspecified"]* | *[P1, A2]* | *[Observable condition, threshold, or evaluation]* |
| **R2** | *[ ]* | *[ ]* | *[ ]* | *[ ]* |
| **R3** | *[ ]* | *[ ]* | *[ ]* | *[ ]* |

**Non-functional requirements** *Usually 2 to 4, set with engineering. Only the standards that change how it's built or whether it can launch: availability, performance, monitoring, security, privacy, accessibility.*

| **ID** | **Requirement** | **Acceptance criteria (go / no-go)** |
|---|---|---|
| **N1** | *[e.g., stays available at peak; fails without losing data]* | *[e.g., 99.9% uptime; p95 under 2s; on-call alerted within 5 min]* |
| **N2** | *[ ]* | *[ ]* |

**Reuse**

| | |
|---|---|
| **Existing services to leverage** | *[Platforms, APIs, data, or components already built that we can use instead of building. the define skill checks the codebase and earlier PRDs.]* |
| **Reusable by others** | *[What other teams or products could use this, and what must be built to make that possible.]* |

### 4A. Amendment form (enhancements only)

*Use this instead of the requirements tables above when changing an existing product. Requirement IDs continue from the PRD being amended.*

| **ID** | **Change** | **Persona** | **Existing behavior** | **Desired behavior** | **Traces to** | **Acceptance criteria** |
|---|---|---|---|---|---|---|
| **R12** | *[Added / Modified / Removed]* | *[P-01 / unspecified]* | *[What it does today, per code and docs. Note any conflict between them.]* | *[What it should do]* | *[P#, A#, original R#]* | *[ ]* |

| | |
|---|---|
| **Unchanged behavior** | *[What must keep working exactly as it does today]* |
| **Backward compatibility** | *[Data, API, or user-facing compatibility that must be kept]* |
| **Regression requirements** | *[Existing flows and tests that must still pass]* |

## 5. Phasing & Value Slices

*Phase 1 is the smallest slice that delivers real customer value, not the smallest thing we can build. Every phase delivers customer value or validated learning. If we reach the outcome early, later phases may not be needed.*

| **Phase** | **Who gets what value** | **Requirements** | **Expected impact or learning** | **Exit criteria · timing** |
|---|---|---|---|---|
| **1:** *[Name]* | *[Pilot group + what improves for them]* | *[R1, R2]* | *[Metric movement or what we'll learn]* | *[What must be true to expand]* |
| **2:** *[Name]* | *[Additional users or use cases]* | *[ ]* | *[ ]* | *[ ]* |

## 6. Dependencies & Enablers

*Work outside this team needed to unlock the capability. Estimates are fine at first.*

| **Team / system** | **Specific ask** | **Need by** |
|---|---|---|
| *[Team or system]* | *[Deliverable, decision, data, API]* | *[Date or phase]* |

| | |
|---|---|
| **Other enablers** | *[Tech, process, or business needs for a good end-to-end experience. Walk through the full journey, upstream and downstream.]* |

## 7. Validation & Experimentation Plan

*One to three tests on assumptions still below High confidence, or on the core value drivers. Pass/fail thresholds are set before the test runs. A/B where credible; prototypes, pilots, usability studies, pre/post comparisons, shadow tests, and AI evals are equally valid.*

| **ID** | **Assumption tested** | **What we'll change** | **Metric and win threshold** | **Method + audience** | **If it fails** |
|---|---|---|---|---|---|
| **T1** | *[A#]* | *[e.g., placement, default, price, copy, workflow step]* | *[Section 3 metric + how much movement counts as a win]* | *[A/B, prototype, pilot, usability, pre/post, shadow, evaluation + who]* | *[Rethink, cut scope, or stop]* |

## 8. Risks & Open Questions

*Usually 2 to 5 items most likely to change value, scope, timing, or adoption. Don't repeat what section 7 already tests.*

| **Risk or open question** | **Impact if wrong / unresolved** | **Mitigation or decision needed** | **Owner · by when** |
|---|---|---|---|
| *[ ]* | *[ ]* | *[ ]* | *[ ]* |

## 9. Launch, Adoption & Results

| | |
|---|---|
| **Rollout plan** | *[When relevant: path from pilot to full release, feature flags, expansion gates, support readiness, rollback.]* |
| **Go-to-market** | *[When relevant: how users will hear about it and why they'll care. Message, channels, timing.]* |
| **Results review** | *[Who checks results against section 3 targets, and when (e.g., 30 / 60 / 90 days). the outcome review drafts the review.]* |

## 10. Decisions

*Gate decisions and material choices that shaped this PRD. The full log is in the initiative's `decisions.md`; list only what a reader of this PRD needs.*

| **Date** | **Decision** | **By** | **Risks accepted** |
|---|---|---|---|
| *[YYYY-MM-DD]* | *[e.g., Intent gate approved: proceed to spec with A3 at Low confidence]* | *[Name]* | *[ ]* |

## 11. Contributors and changes

*Everyone who has worked on this PRD, and what each person changed, one row per edit. Add a row every time the PRD changes and add the person to `contributors` in the front matter. Name the person who asked for or approved the change, and say when Claude drafted it.*

| **Version** | **Date** | **Who** | **What changed** |
|---|---|---|---|
| *[0.1]* | *[YYYY-MM-DD]* | *[Name, and "Claude (AI-assisted)" if drafted by Claude]* | *[e.g., First draft from discovery]* |

## PRD readiness check (Intent gate)

*the define skill checks these before asking for approval and reports any that fail.*

- [ ] The problem is an outcome gap with evidence and a root cause, not a solution in disguise.
- [ ] Every requirement traces to a problem, an assumption, or a named constraint, and has testable acceptance criteria.
- [ ] Every claim a decision rests on is labelled; no assumption is presented as fact.
- [ ] Fidelity matches timing: near-term work is committed; later work is directional, with ranges and named gaps.
- [ ] We explored genuinely different solutions and can say why this one wins; scope fits within about 3 to 6 months.
- [ ] Success is measurable, with baselines or a plan to get them.
- [ ] Every requirement names its persona (or says "unspecified" because none are defined); personas used are listed in the Intent summary.
- [ ] Amendments only: existing behavior, unchanged behavior, and regression needs are stated.
- [ ] Open questions that block the technical design are resolved or have an owner.
- [ ] Contributors are named in the front matter, and every version has a row in section 11 saying who changed what.
- [ ] `Guardrails.md` checks pass: no open Blocks, and every open Warn is listed for the approver.

**Principle:** *Only add content that helps a person decide or helps an assistant build. Everything else is theater.*
