---
artifact: guardrails-index
version: 0.2
status: draft
updated: 2026-11-26
applies_to: all Wincraft skills, all initiatives
---
<!-- Wincraft v0.4.0 · Created 2026-11-27 18:19 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

# Guardrails

**Contents**

- Part A: Human guardrails
  - A1. Approvers
  - A2. Who does what, when
- Part B: System guardrails
  - Where each guardrail is checked
  - How guardrails show up in artifacts
  - Setting up guardrail references
  - Project configuration (shared section)


> **Read this first**
>
> - **Two kinds of guardrails.** Part A says which person decides what, and when. Part B lists the rules the system applies on its own, so that governance lives inside every artifact instead of in a separate review process. Each system guardrail has its own spec in this folder.
> - **Generic by design.** These files define roles and rules. Each project fills in names, emails, and its own policy sources in `product/config.yaml`. One person can hold many roles; in a solo project, write the same name in every row.
> - **Enforcement levels.** **Block**: the skill stops until the issue is fixed or the named approver accepts an exception. **Warn**: the skill flags the issue inline and continues. Every exception and every Warn still open at a gate is logged in the initiative's `decisions.md`.
> - **Fixed rules (🔒)** can be tightened by a project but never loosened.
> - **Claude flags, people decide.** Guardrails make Claude raise issues early and route them to the right person. They are not legal, security, or accessibility sign-off.

---

# Part A: Human guardrails

## A1. Approvers

*Who approves what, and when. Fill in names per project in `product/config.yaml` under `approvers`. At each gate the orchestrator stops and names the approver from this table.*

| **Gate** | **What is approved** | **When** | **Approver role** | **Name** | **Email** | **Backup** |
|---|---|---|---|---|---|---|
| **Intent gate** | The right problem, enough evidence, and the right outcome: the PRD, with the discovery summary and any risks accepted on Low-confidence assumptions | After `prd.md` is drafted and passes its readiness check | PRD owner (Product Manager); also Product Leadership for size L | *[ ]* | *[ ]* | *[ ]* |
| **Plan gate** | `spec.md` meets the intent (Product), `plan.md` is the right way to build it (Engineering), and the experience is right (UX) | After `spec.md` and `plan.md` | PRD owner (spec) + Engineering Lead (plan) + Product Designer (UX, if there's UI) | *[ ]* | *[ ]* | *[ ]* |
| **Code review** | Each code change | Each pull request | Designated reviewer (never the AI that wrote it) | *[ ]* | *[ ]* | *[ ]* |
| **Brand exception** | Deviation from the brand guardrail | When raised | Brand owner | *[ ]* | *[ ]* | *[ ]* |
| **Design system change** | New or changed shared components, tokens, or patterns, and any one-off component | When raised (see DS spec) | Design system owner | *[ ]* | *[ ]* | *[ ]* |
| **Security / privacy review** | Changes that trigger a security or privacy review, and any exception | When triggered (see SEC spec) | Security owner | *[ ]* | *[ ]* | *[ ]* |
| **Operational readiness** | Monitoring, runbook, rollback, and support are ready | Before the Ship gate | Operations / on-call owner | *[ ]* | *[ ]* | *[ ]* |
| **Accessibility exception** | Shipping with a known accessibility gap | When raised | Accessibility owner (or Product Designer) | *[ ]* | *[ ]* | *[ ]* |
| **Compliance / legal review** | Changes that trigger a compliance or legal review | When triggered (see CMP spec) | Compliance / Legal owner | *[ ]* | *[ ]* | *[ ]* |
| **Ship gate** | Shipping to customers, and the rollout plan | After `tasks.md` ship readiness passes | Release Owner | *[ ]* | *[ ]* | *[ ]* |
| **Outcome verdict** | Iterate, expand, or stop, from `insights.md` | 30 / 60 / 90 days after release (set in PRD §9) | Product Manager, with Product Leadership | *[ ]* | *[ ]* | *[ ]* |

**Which gates apply** *Every initiative goes through Ideate, Construct, and Operate; size sets how much each gate covers. Skipping a gate needs a reason in `decisions.md`. Code review and the Ship gate are never skipped. Review gates (brand, design system, security, operations, accessibility, compliance) join whenever their trigger fires, whatever the size.*

| **Size** | **Intent gate** | **Plan gate** | **Code review** | **Ship gate** | **Outcome verdict** |
|---|---|---|---|---|---|
| XS fix or tweak | One-line confirmation | Only if code paths change | ✓ | ✓ | optional |
| S change | ✓ (PRD amendment) | ✓ | ✓ | ✓ | ✓ |
| M new capability | ✓ | ✓ | ✓ | ✓ | ✓ |
| L new product or market | ✓ (with Product Leadership) | ✓ | ✓ | ✓ | ✓ |
| Urgent | Afterwards, if follow-up work is needed | Brief spec and plan | ✓ | ✓ (expedited) | Post-incident review |

## A2. Who does what, when

*Work people own outside the approval gates. Claude prepares everything it can; these are the steps only a person can do.*

| **Who (role)** | **What** | **When** | **What Claude prepares** | **Name** |
|---|---|---|---|---|
| Initiator | Describes the idea or request; answers framing questions | Ideate: understand the need | Problem statement and questions with suggested answers | *[ ]* |
| Product Manager | Provides business context that isn't written down anywhere | Ideate, when asked | Specific questions, bundled | *[ ]* |
| Product Manager / Researcher | Talks to real customers (interviews, pilots, pricing conversations) | Discovery, when an assumption needs customer evidence | Recruiting message, script, notes template, synthesis of results | *[ ]* |
| Product Manager / Analyst | Pulls analytics or data Claude can't reach | Discovery and Operate | The exact query or report, and what each result would mean | *[ ]* |
| Product Designer | Runs usability tests; confirms design-system fit | Discovery and the Plan gate | Test tasks, prototype spec, success criteria | *[ ]* |
| Design system owner | Decides on gaps and contributions to the design system | When DS-09 or DS-12 fires | Gap description, proposed component, affected areas | *[ ]* |
| Engineering Lead | Confirms feasibility; flags architecture constraints | Discovery and the Plan gate | Repo assessment, options, and risks | *[ ]* |
| Business partner | Validates the business case numbers | Before the Intent gate, for work delivering this quarter | Value-driver model with assumptions labelled | *[ ]* |
| Security / Compliance owners | Answer review questions Claude flags | When a trigger fires | The trigger, the affected requirements, and a pre-filled review checklist | *[ ]* |
| Operations owner | Confirms on-call, alerts, and runbook | Before the Ship gate | Draft runbook, alert list, rollback steps | *[ ]* |
| Release Owner | Runs or authorizes the deployment | Ship gate | Release notes, checklist, rollback plan | *[ ]* |
| Product Manager | Shares results and customer feedback after launch | Operate | `insights.md` draft against PRD targets | *[ ]* |

**Response times** *Optional. If an approval waits longer than this, the orchestrator reminds the approver, then the backup.*

| **Gate type** | **Target response** | **Then** |
|---|---|---|
| Urgent | *[e.g., 4 hours]* | Escalate to backup |
| Review gates | *[e.g., 2 business days]* | Remind, then escalate to backup |
| Standard gates | *[e.g., 2 business days]* | Remind, then escalate to backup |

---

# Part B: System guardrails

*Each guardrail has a spec with the same shape: purpose, when it applies, sources of truth, rules (ID, level, who checks, when), review triggers, what goes in each artifact, and configuration. A flag in an artifact points to a rule ID, for example `⚠ SEC-04`.*

| **Code** | **Guardrail** | **Spec** | **Main question it answers** | **Review owner** |
|---|---|---|---|---|
| **BR** | Brand | [`br.md`](br.md) | Does everything customer-facing look, sound, and claim what the brand allows? | Brand owner |
| **DS** | Design System | [`ds.md`](ds.md) | Is the UI built from the system's tokens, components, and patterns, and does the system grow cleanly? | Design system owner |
| **SEC** | Security & Privacy | [`sec.md`](sec.md) | Is data protected, is access controlled, and does the AI itself handle data safely? | Security owner |
| **OPS** | Operations | [`ops.md`](ops.md) | Can we run it, see it, roll it back, and support it? | Operations owner |
| **A11Y** | Accessibility | [`a11y.md`](a11y.md) | Can everyone use it, including people with disabilities? | Accessibility owner |
| **CMP** | Corporate Compliance | [`cmp.md`](cmp.md) | Does it meet the laws, regulations, and company policies that apply? | Compliance / Legal owner |
| **INT** | Product Integrity *(other)* | [`int.md`](int.md) | Is the evidence real, are decisions properly approved, and does everything trace? | Product Manager |
| **AI** | Responsible AI *(other)* | [`ai.md`](ai.md) | Is AI used safely, both by the workflow and inside the product? | Product Manager + Security owner |
| **LEAN** | Lean Process *(other)* | [`lean.md`](lean.md) | Are we doing only the work and artifacts that add value? | Product Manager |
| **PER** | Personas *(other)* | [`per.md`](per.md) | Does every feature name the persona it is for? (personas live in `product/personas/`, never invented; Warn only) | Product Manager |

## Where each guardrail is checked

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

## How guardrails show up in artifacts

- **Inline flags.** An open Warn sits where it applies, for example: `⚠ INT-04: external signal from competitor reviews, not from our customers.`
- **Review triggers.** When a trigger fires, the artifact gets a "Reviews required" line naming the guardrail, the trigger, and the approver from A1.
- **Gate summary.** Every gate message lists Blocks resolved, Warns still open, reviews required, and the approver's choice on each.
- **Front matter.** Each artifact records `guardrails_checked: [date]`, `open_flags: [IDs]`, and `reviews_required: [codes]`.
- **Decisions log.** Every exception and accepted risk is logged with the rule ID, who accepted it, and why.

## Setting up guardrail references

*Most guardrails need project references to check against: a brand guide, a design system, a security policy, the markets you sell in. The skills never guess these. Each spec ends with a **Setup** section listing what it needs, the defaults, and what happens when nothing is set.*

### How to add references

Either way works, and both end up in `product/config.yaml`:

1. **Tell Claude.** For example: "Our brand guide is at docs/brand.md and we use the `acme-design-system` skill." Claude writes the config and shows you the change.
2. **Edit `product/config.yaml` yourself**, under the guardrail's key. Each spec's Setup section shows the exact block to paste.

A reference can be a repo path, a URL, a skill name, or a short value (for example `markets: [US, CA]`). Anything Claude can't open is flagged as "reference not reachable" rather than ignored.

### What the skill does when references are missing

1. **Project setup (first run).** The orchestrator checks each enabled guardrail. For each one with missing references, it asks one bundled question per guardrail, offering what it detected in the repo as a suggested answer (for example "I found tokens in `src/styles/tokens.css`. Use these as the design system?"). You can answer, say **skip**, or say **not applicable**.
2. **First time it matters.** If a guardrail was skipped and an initiative later needs it (for example, the first UI work with no design system set), Claude asks once more, at that point only.
3. **Still not set.** Claude records `status: skipped` (or `not_applicable`) for that guardrail, stops asking, and marks every affected artifact:
   - In the front matter: `guardrails_not_configured: [BR, DS]`
   - At the top of the artifact, one line per guardrail:
     > ⓘ **Brand guardrail not configured.** Brand rules that need a brand source were not checked and will not be called out in this content. To turn them on, add references in `product/config.yaml` or ask Claude to set up the brand guardrail.
   - In every gate summary, under "Not checked".
4. **Rules that need no reference still apply.** Fixed rules (🔒) that don't depend on a project source, such as never inventing brand claims (BR-05), never putting secrets in artifacts (SEC-03), or never inventing evidence (INT-01), are always checked. The notice above covers only rules that depend on the missing references.

### Setup status at a glance

| **Guardrail** | **Needs references?** | **Default if not set** |
|---|---|---|
| BR Brand | Yes | Not checked; neutral placeholder styling |
| DS Design System | Yes | Not checked; Claude offers any component library it finds in the repo |
| SEC Security & Privacy | Partly | Default data classes and CI checks found in the repo; workflow rules always on |
| OPS Operations | Partly | Default readiness checklist; tool-specific checks not called out |
| A11Y Accessibility | No (has a default) | WCAG 2.2 AA |
| CMP Corporate Compliance | Yes | Not checked; regime and market rules not called out |
| INT Product Integrity | No | Always on |
| AI Responsible AI | Partly | Workflow rules on; approved-model and policy checks not called out |
| LEAN Lean Process | No | Always on |
| PER Personas | Yes | On; Warn only. Asks the person to create personas when none exist |

```yaml
# Each guardrail block in product/config.yaml carries a status the skills maintain:
brand:
  status: configured      # configured | skipped | not_applicable
```

## Project configuration (shared section)

*Each spec adds its own section to `product/config.yaml`. This part is shared.*

```yaml
approvers:
  default:          { name: "", email: "" }   # used for any gate left empty below
  intent:           { name: "", email: "", backup: "" }   # Intent gate: right problem, outcome, evidence (PRD owner)
  plan_product:     { name: "", email: "", backup: "" }   # Plan gate: PRD owner
  plan_engineering: { name: "", email: "", backup: "" }   # Plan gate: engineering lead
  plan_design:      { name: "", email: "", backup: "" }   # Plan gate: product designer (when there's UI)
  code_review:      { name: "", email: "", backup: "" }
  brand:            { name: "", email: "", backup: "" }
  design_system:    { name: "", email: "", backup: "" }
  security:         { name: "", email: "", backup: "" }
  operations:       { name: "", email: "", backup: "" }
  accessibility:    { name: "", email: "", backup: "" }
  compliance:       { name: "", email: "", backup: "" }
  ship:             { name: "", email: "", backup: "" }   # Ship gate: release owner
  outcome:          { name: "", email: "", backup: "" }   # Outcome verdict
response_times:
  urgent: 4h
  review: 2bd
  standard: 2bd
guardrails:
  enabled: [BR, DS, SEC, OPS, A11Y, CMP, INT, AI, LEAN, PER]   # INT and SEC can't be disabled
  overrides: {}          # tighten only, e.g. { A11Y-03: Block }
```
