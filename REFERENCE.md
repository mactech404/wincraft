<!-- Wincraft v0.4.0 · Created 2026-11-27 20:49 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->
# Wincraft: a lean product development model for Claude

*A nod to Playing to Win: build to win, not to follow a process.*

**Say what you want to build. Claude does the product work and stops only for your decisions.**

Wincraft turns Claude Code into a product partner. It takes an idea from "I want to build this" through validation, requirements, build, and release to measured results. It researches whether the problem is real, tells you plainly how confident it is, prepares customer tests when desk research isn't enough, and writes the requirements, all with you approving each key decision.

No product management background needed. Claude explains each step as it goes.

**New here?** Start with the [getting started guide](README.md) on the front page of this repository.

> Built on SVPG product discovery (value, usability, feasibility, viability), Playing to Win strategy, and adaptive agile, with the ceremony taken out. Only the artifacts that help someone decide or build.

## Contents

1. [How it works with your project](#how-it-works-with-your-project)
2. [Install and first run](#install-and-first-run)
   - [Cost and speed: your options](#cost-and-speed-your-options)
3. [Set up your sources](#set-up-your-sources)
4. [Personas](#personas)
5. [The process](#the-process)
6. [The outputs and how to use them](#the-outputs-and-how-to-use-them)
7. [When you have no data](#when-you-have-no-data)
8. [Things you can say](#things-you-can-say)
9. [Who decides what](#who-decides-what)
10. [Guardrails](#guardrails)
11. [What Wincraft runs, reads and sends](#what-wincraft-runs-reads-and-sends)
12. [Testing the plugin](#testing-the-plugin)
13. [Status](#status)
14. [License and credit](#license-and-credit)

## How it works with your project

Wincraft is installed once and then **runs inside whatever project folder you open in Claude Code**. It does not copy itself into your repo. It reads your project, and writes its own work into two plain-markdown folders in your repo:

```
your-project/
  CLAUDE.md, AGENTS.md, README, docs/   ← Wincraft READS these to learn your project
  product/                              ← Wincraft's settings and project-level knowledge
  initiatives/                          ← one folder per feature or idea, with all its documents
```

**For best results, start Wincraft from inside your project.** Open your project folder first (in Claude Code, Copilot, Codex, or a ChatGPT project that has your files) so Wincraft can see `CLAUDE.md`, `AGENTS.md`, your README and `docs/`. Without them it still works, but it starts from the idea alone and your answers will be more generic.

**Context first.** The first time it runs, and again whenever those files change, Wincraft scans your project root for agent-instruction files (`CLAUDE.md`, `AGENTS.md`), your README, `docs/`, architecture decision records, package files and project skills. It writes a one-page summary to `product/context.md`: what the product is, what already exists, how it's built, and the rules new work must follow. Every line cites the file it came from, and gaps ("no architecture doc found") are stated plainly. New features and PRDs are framed against this summary, so Wincraft spots overlap with what you already have and respects your conventions. You can correct `product/context.md` by hand, and your edits are kept.

It skips any file that may hold secrets (environment files, keys, certificates, credential stores) and never copies secrets into documents. It never asks you for an API key or password.

Commit `product/` and `initiatives/` to git. Your team then shares the same settings, context and history.

## Install and first run

In Claude Code:

```
/plugin marketplace add mactech404/wincraft
/plugin install wincraft@wincraft
```

Then open your project folder and say what you want:

```
I want to add price-drop alerts for buyers watching an item.
```

or run `/wincraft:start`.

The first time, Wincraft sets itself up without a form: it detects your product name, picks sensible defaults (you approve everything, Claude runs each stage and stops only for your decisions), tells you what it chose in one line, builds the project context, and carries on with your request. Change any default by saying so.

**Using GitHub Copilot (CLI or VS Code)?** A Copilot version of the skill is in [`copilot/`](copilot/README.md). Install it from GitHub with `gh skill install mactech404/wincraft wincraft` (GitHub CLI 2.90 or later), or copy `copilot/wincraft` into `.github/skills/` in your project.

**Using ChatGPT or Codex?** See [`chatgpt/`](chatgpt/README.md). It is tested in Codex CLI. It also installs in the ChatGPT app from the zip on the releases page; full runs there are untested.

To try it from a local copy before publishing, use `/plugin marketplace add /path/to/wincraft`.

### Cost and speed: your options

Wincraft does real work (research, writing several documents), so a run uses tokens. You choose how much to spend. The table says what each option costs you in quality, so you can decide.

**Optional cost guard.** Claude's plugin directory doesn't allow command hooks in listed plugins, so the spend check ships as an add-on you install yourself: [`extras/cost-guard/`](extras/cost-guard/README.md). When your estimated session spend passes $5 (configurable), Claude stops and asks: continue, stop here, or continue and don't ask again. The figure is an estimate (list prices, no subagent usage). Without the add-on, use Claude Code's own usage view.

**Already trimmed, with no change to the documents:** guardrail specs are read only when a step needs them, Construct and Operate instructions load only when you reach those stages, and the PRD's how-to-read boilerplate is no longer copied into every PRD.

**Using Wincraft day to day**

| **Option** | **How** | **Effect on cost** | **Effect on quality** |
|---|---|---|---|
| Keep requests small | Say "XS" or "S" changes plainly ("a copy fix", "add a field"). Wincraft sizes work and skips what it doesn't need | Large saving on small work | None. Small work doesn't need deep discovery |
| Provide your own evidence | Put research, tickets and data in `product/evidence/` | Fewer web searches | Usually better: your customers' evidence beats outside research |
| Provide context and personas once | `CLAUDE.md`/`AGENTS.md`, `product/personas/` | Fewer clarifying questions and less re-reading | Better fit to your project |
| Expert mode | Say "switch to expert mode" | Fewer explanatory words | None on the documents; shorter explanations |
| Skip optional setup | Skip guardrails you don't need ("skip"); they're noted as not checked | Saves guardrail reading and review | Those checks don't run, and each document says so |
| Pick the model | Use Claude Code's `/model` | A smaller model costs less | **Can lower quality.** Research and judgment are weaker on smaller models; try it on small work first |
| Stop at the first gate | Answer **stop** or **test first** at the Intent gate | Avoids writing the spec and plan for ideas that aren't worth building | None. This is the cheapest way to avoid wasted work |

**Testing the plugin itself** (see [Testing the plugin](#testing-the-plugin))

| **Option** | **How** | **Effect on cost** | **Effect on quality of the results** |
|---|---|---|---|
| Skip the no-plugin comparison | `--ablation none` | About half | You lose the "with vs. without" comparison. Do it once at the end |
| Fewer runs | `--runs 1` | Proportional | One run is noisy; use 3 for a final check |
| One case at a time | `--case <name>` | Proportional | None |
| Spending cap | `--max-cost-usd 5` | Stops runaway cost | A run that hits the cap is incomplete |
| Cheaper model while iterating | `--model <model>` | Lower per run | Behavior differs from the real model; confirm with a final run |
| Fewer turns / no web tools | Lower `max_turns`, drop `WebSearch` and `WebFetch` from cases that don't test research | Lower per run | Lowers realism for those cases |

As a rule of thumb: the options marked "None" are free. The model and turn-limit options trade quality for cost, so use them for quick checks, not for judging results.

## Set up your sources

Wincraft works with nothing but your request. It gets better the more of your own material it can read. These are the things you may want to provide. **Everything is optional**: if you skip one, Claude says so in each document instead of guessing.

| **Source** | **Where to put it** | **What it feeds** |
|---|---|---|
| Agent instructions | `CLAUDE.md` or `AGENTS.md` in the project root | Project context: what the project is, its rules and conventions |
| Project docs | `README`, `docs/`, ADR folders | Project context and overlap checks |
| **Personas** | `product/personas/*.md`, one file per persona | Who every feature is for ([details](#personas)) |
| Product strategy | `product/strategy.md` (Claude can draft one for you to correct) | Strategy fit check for new capabilities |
| Research and feedback | `product/evidence/` (interviews, tickets, survey exports, analytics) | Discovery. Personal data is removed before saving |
| Brand guide | Path or skill named in `product/config.yaml` | Brand guardrail: copy, claims, tone |
| Design system | Tokens, components, Storybook, or a design-system skill | Design system guardrail: reuse and gaps |
| Security policy | `SECURITY.md`, data classes, CI scans | Security and privacy guardrail |
| Operations | Runbooks, monitoring, feature flags | Operations guardrail: rollout and rollback |
| Accessibility | Standard (default WCAG 2.2 AA), CI checker | Accessibility guardrail |
| Compliance | Markets you sell in, policies, regimes | Compliance guardrail |
| Approvers | Names in `product/config.yaml` | Who is asked at each gate |

To set these up, say **"set up guardrails"** for a guided three-minute pass (it detects what's already in your repo and only asks about the rest), or tell Claude at any time: "our brand guide is in docs/brand.md", "add Sam as security approver", "our design system is in packages/ui".

## Personas

Every feature Wincraft suggests names **the persona it is intended for**, so nobody builds "for users" in general.

- **Wincraft never invents personas.** You create them. If none exist, it says "Personas: none defined", offers you a blank template, marks scope "unspecified" and carries on.
- **One markdown file per persona** in `product/personas/` (the folder is configurable with `personas.dir`). Use the template at [`plugins/wincraft/shared/templates/persona.md`](plugins/wincraft/shared/templates/persona.md):

  ```yaml
  ---
  id: P-01
  name: Casual buyer
  role: primary            # primary | secondary | non-target
  evidence: validated      # hypothesis | validated
  ---
  ```

  followed by who they are, goals, pain points, what success looks like for them, how you know, and what's *not* for them.
- **Where they show up:** the PRD's Intent summary lists the personas used; each requirement, user story and phase names its persona; discovery names who the problem belongs to; and the Intent gate message includes a persona line.
- **Persona checks only call things out, they never block.** At the Intent gate you'll see `Personas: P-01, P-02`, or `Persona gap: none defined`, or `Persona flag: R3 serves only P-04 (non-target)`.
- **A persona marked `evidence: hypothesis` is described as a hypothesis**, never as fact.
- **They learn from results.** After release, `insights.md` includes "Persona learnings" with proposed updates to your persona files. You approve each change; Wincraft never edits a persona file on its own.
- Use roles and pseudonyms, never real people's names or contact details.

## The process

Three continuous stages and four decisions for you. Everything in between, Claude does.

```
 You: "I want to build X"
   │
   ▼
 IDEATE     understand the need → define the outcome → plan the build
            (project context, framing and sizing, strategy fit, discovery with
             cited evidence, PRD with a prototype alongside it, then spec and plan)
            ✋ Intent gate: right problem, enough evidence, right outcome?
            ✋ Plan gate:   spec meets intent, plan is the right way to build?
   │
   ▼
 CONSTRUCT  break into tasks → build → test and evaluate
            ✋ Ship gate:   ready for customers?
   │
   ▼
 OPERATE    deploy and monitor → respond → verify outcomes
            ✋ Outcome verdict: iterate, expand, or stop?
   │
   └──▶ what you learn (including persona learnings) starts the next idea
```

**Size sets the depth.** Claude sizes every request first and says why.

| Size | Looks like | How deep Ideate goes |
|---|---|---|
| **XS** | Copy change, small fix | One-line confirmation and a lightweight PRD |
| **S** | Change to an existing feature | PRD as an amendment; discovery only for a shaky assumption |
| **M** | New capability | Full discovery, PRD and spec |
| **L** | New product or market | Strategy fit first, then everything |
| **Urgent** | Incident, security or data issue | Straight to a fix |

**At each ✋ gate** you get a short message with: what we now know, Claude's recommendation with its confidence, the risks you'd be accepting, anything not checked, and the personas involved. At the Intent gate the options are **proceed · test first · stop** (the other gates use approve, revise, park or stop). Claude never approves a gate for you.

Prefer to lead each step yourself? Say "switch to assisted mode" and Claude pauses after every step for your review.

## The outputs and how to use them

One short chain of living documents per initiative. Each builds on the last and gets **updated, not replaced**, when things change. They are plain markdown in your repo, readable by people and agents, and version history is git.

```
product/
  config.yaml        # settings, approvers, guardrail references (Claude maintains it; you can edit it)
  context.md         # one-page summary of your project, built from your own files
  strategy.md        # one-page product strategy (optional)
  personas/          # one file per persona, written by you
  evidence/          # research, feedback and data you drop in
initiatives/
  2026-11-price-alerts/
    discovery.md     # framing, personas, strategy fit, evidence, tests, options
    discovery-kit/   # interview scripts, surveys, analytics queries, prototypes
    prd.md           # product intent: the source of truth, with a short intent summary
    spec.md          # what it must do: stories, acceptance criteria, behavior
    plan.md          # how it's built: architecture, data, files, APIs
    tasks.md         # small, verifiable tasks with PR links
    insights.md      # results after launch, persona learnings, and what to do next
    decisions.md     # every gate and key decision: who, when, why, what it replaces
    state.yaml       # where it stands, plus cycle time and effort
```

| **Output** | **What it is** | **How to use it** |
|---|---|---|
| `discovery.md` | What we know, what we're assuming, evidence with sources and access dates, and the riskiest assumption | Read the "Discovery summary" at the end. If it says **test first**, run the tests in `discovery-kit/` and bring the results back |
| `discovery-kit/` | Ready-to-run tests: interview script and recruiting message, survey, landing-page copy, database queries, a prototype, each with pass/fail thresholds set up front | Hand them to whoever runs the test. Share the results with Claude to update the recommendation |
| `prd.md` | **The source of truth for intent**: the problem, who it's for (personas), success measures, requirements, phasing, risks. Starts with a short Intent summary | Approve it at the Intent gate. Share it with stakeholders, or ask Claude to convert it to Word, Google Docs, Confluence or Notion once approved |
| `spec.md` | What the solution must do, with user stories (each naming its persona) and acceptance criteria | The PRD owner confirms it meets the intent. Use it as the test checklist |
| `plan.md` | How it will be built, from your actual repo: components, data, APIs, rollout and rollback | Engineering reviews it at the Plan gate |
| `tasks.md` | Small tasks, each traced to an acceptance criterion, with status and PR links | The build checklist. Each PR references a task |
| `insights.md` | Results against the PRD targets, user and incident signals, persona learnings, and a verdict | Read it at the Outcome verdict. New ideas from it start the next initiative |
| `decisions.md` | The log of every decision and who made it | Audit trail. Revisit when a past decision is questioned |
| `state.yaml` | Stage, status, who it's waiting on, cycle time | Powers "status". You rarely need to open it |

**Example of how a requirement reads in the PRD:**

| ID | Requirement | Persona | Traces to | Acceptance criteria |
|---|---|---|---|---|
| R1 | Buyers who saved a listing get one email when its price drops 5% or more | P-01 Casual buyer | P1, A2 | Alert sent within 1 hour of the change; at most one per listing per week |

If no personas are defined, the Persona column says "unspecified" and the Intent gate notes the gap.

## When you have no data

Most people don't have research lying around. Wincraft handles that:

- **It searches for evidence itself**: forums, reviews, competitor pricing, public market data. Every finding is cited with a link and an access date, and labelled as an external signal, not proof.
- **It's honest about confidence.** Research about other people's customers alone is never more than Low confidence in yours. "Nothing found" is reported as a result.
- **For what only customers can answer, it gives you a ready-to-use kit**: who to talk to, a recruiting message, an interview script, survey questions, landing-page copy, or a clickable prototype, plus pass/fail thresholds set before you start.
- **When you bring results back** (notes, transcripts, survey exports), it synthesizes them and updates the recommendation.

## Things you can say

| Say | What happens |
|---|---|
| "I have an idea for…" / "We should add…" | Starts a new initiative |
| "Continue" / "Let's keep going on price alerts" | Resumes where it left off |
| "Status" / "What's waiting on me?" | Lists every initiative and what each is waiting on |
| "How are we doing?" | Cycle time, effort, and value delivered across initiatives |
| "What do we need to decide this week?" | An agenda for your team's working session: pending decisions, gates, risks, each with a recommendation |
| "Refresh context" / "What do you know about this project?" | Rebuilds or shows `product/context.md` |
| "Here are the results" / "Something broke" | Updates insights, or handles an urgent fix |
| "Is this worth building?" | Runs discovery on its own |
| "Write the PRD" | Writes or updates the PRD |
| "Our brand guide is in docs/brand.md" | Adds a guardrail reference |
| "Set up guardrails" | Guided 3-minute setup |
| "Switch to expert mode" | Fewer explanations, bundled questions |

## Who decides what

You own the outcome; Claude owns the execution. Only **critical** decisions stop the work: the four gates, anything a guardrail blocks, scope changes, and anything hard to undo. Everything else, Claude decides, records as a key design decision, and keeps going; your team can overturn it at its next working session. For teams, two short cross-functional working sessions a week keep decisions moving without waiting on meetings or approvals.

## Guardrails

Governance is built into the content, not added as extra process. Wincraft checks every document against guardrails for **brand, design system, security and privacy, operations, accessibility, corporate compliance, product integrity, responsible AI, lean process, and personas**, and names the right approver when something needs a human review.

Guardrails that need your references (for example, your brand guide or the markets you sell in) are optional. If you skip one, Claude says so in each document ("Brand guardrail not configured…") instead of guessing. Some rules always apply, such as never inventing evidence, personas or business rules, and never putting secrets in documents. Persona checks only ever warn.

Details: [`plugins/wincraft/shared/guardrails/README.md`](plugins/wincraft/shared/guardrails/README.md)

## What Wincraft runs, reads and sends

Wincraft is mostly instructions (skills and templates) for Claude. Nothing runs in the background. Everything it does is listed here.

- **Reads:** files in the project you open: `CLAUDE.md`, `AGENTS.md`, README, `docs/`, package files, ADRs, `product/` and `initiatives/`. It skips files that may hold secrets (environment files, keys, certificates, credential stores). It needs no API keys, tokens or passwords and asks for none.
- **Writes:** only inside your project, to `product/` and `initiatives/` (markdown and YAML).
- **Network:** during discovery, Claude's own web search and page-fetch tools look up public information. Search queries use generic terms and never include your product name (if unreleased), customer names, internal numbers or unreleased plans. Wincraft has no servers and sends nothing to its author or any third party.
- **No hooks.** Wincraft installs no hooks and runs no commands on your computer. The optional [cost guard](extras/cost-guard/README.md) is a separate add-on you install yourself.
- **Does not:** change your Claude Code permission settings, install anything, or run code from your project.

## Testing the plugin

The plugin ships an eval suite in `plugins/wincraft/evals/`. Each case gives Claude a realistic request and a judge checks the answer, with and without the plugin, so you can see what it adds.

```
claude plugin eval plugins/wincraft --allow-tools Write WebSearch WebFetch
```

The `--scaffold` flag is only needed for two extra cases kept in [`extras/evals/`](extras/evals/README.md), because plugin directories don't accept the shell scripts they use. Add `--runs 1` for a cheaper pass. Evals use your Claude usage and run the plugin as you, so only run them on plugins you trust.

## Status

**Version 0.4.18.** Ideate (project context, framing, strategy fit, discovery, PRD, spec) is complete, and every output now names the persona it is for. Construct and Operate run in a lighter form and will be expanded.

The lifecycle model borrows from AI-enabled product development practice: three continuous stages (Ideate, Construct, Operate), a chain of living, agent-readable artifacts, and a dial for how much AI leads versus assists.

## License and credit

Created by **Damir Mustafic** (<mactech404@gmail.com>). Released under the [MIT License](LICENSE): you can use, copy, modify and distribute it, as long as the copyright notice stays. Each file in this plugin carries a short credit line with its version, creation time and licence. Documents Wincraft generates for your project are yours and don't carry that line.
