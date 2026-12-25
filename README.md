<!-- Wincraft v0.4.18 · Generated from GETTING-STARTED.md by extras/guide/build.py. Do not edit by hand: edit GETTING-STARTED.md and run the build. -->
> **Wincraft v0.4.18** · [Web version with search](https://mactech404.github.io/wincraft/) · [Full reference](REFERENCE.md) · [Releases](https://github.com/mactech404/wincraft/releases) · MIT license

# Getting started with Wincraft

## From rough idea to results you can measure

Wincraft turns product work into a clear path from “what if?” to “did it work?” Tell it what you want to build. It helps shape the idea into a product brief, then creates the specifications, build plan, and task list your AI coding tool can work from. After launch, it helps you compare real results with your goals and decide what to do next.

Wincraft automates product management for AI PDLC.

## Make better product decisions, sooner

Wincraft guides you through discovery, definition and planning so you can test whether an idea is valuable, usable, feasible, and viable before committing to build. For larger initiatives, it checks the idea against your product strategy using the Playing to Win framework.

## Give AI a blueprint it can build from

A loose prompt can leave too much room for interpretation. Wincraft turns product intent into connected documents (named artifact set):

- **PRD:** An ever-evolving record of what you’re building, who it’s for, and why it matters
- **Spec:** what the product must do now, with acceptance criteria
- **Plan:** how the work fits your actual project
- **Tasks:** small, traceable steps for implementation

You review and approve the important decisions. If something isn’t right, ask Wincraft to revise it. It updates the document and brings it back for your review.

## Learn whether the work paid off

Each initiative defines how success will be measured, including a baseline and an expected change. Once the work ships, Wincraft compares the results with those targets and helps you decide whether to iterate, expand, or stop. You can see what changed for users and the business, not just that the work was delivered.

## A practical lifecycle, with you in control

Wincraft organizes the work into three stages:

1. **Ideate:** Is this worth building?
2. **Construct:** Build the right thing.
3. **Operate:** Did it work?

It pauses at four decision gates for your approval and never approves a gate on your behalf. Wincraft keeps the process focused on the documents people need to decide and build, without adding ceremony for its own sake.

Wincraft runs in your project folder and stores its work as plain Markdown files in your repository, under `product/` and `initiatives/`. Your product context and decisions stay with the project.

## Get started

You need a project folder and an AI tool that can run Wincraft, such as Claude Code, the ChatGPT app, Codex, or GitHub Copilot. Other setup is optional and explained in step 2.

This guide takes you from an initial idea to your first completed piece of work. Follow the steps in order to see what to do, what Wincraft does, and what you’ll have at the end of each step.

---

## Step 1. Install

Pick the tool you use.

### Claude and Claude Duet (from the plugin directory)

The simplest way. Open the [Wincraft page in the Claude plugin directory](https://claude.ai/customize/plugins/id/35bff630-bfe2-437b-8b91-33bf247f952f%40anthropic-plugin-directory) and add the plugin to your account. Then open your project and start a new session so Wincraft is loaded.

### Claude Code (from the repository)

If you would rather install straight from this repository, run these two lines in Claude Code:

```
/plugin marketplace add mactech404/wincraft
/plugin install wincraft@wincraft
```

### ChatGPT app or Codex

Add a plugin marketplace with these values:

| Field | Value |
|---|---|
| Source | `mactech404/wincraft` |
| Branch or ref | leave empty, or `main` |
| Path or sparse path | **leave empty** |

Then install **Wincraft** from that marketplace. If you get "marketplace root does not contain a supported manifest", you filled in a path. Clear it and add the marketplace again.

Start a chat with `@wincraft` in ChatGPT, or `$wincraft` in Codex.

You can also upload the zip `wincraft-skill-chatgpt-<version>.zip` from the [releases page](https://github.com/mactech404/wincraft/releases).

### GitHub Copilot

Install straight from this repository with the GitHub CLI (version 2.90 or later). Run this in your project folder:

```
gh skill install mactech404/wincraft wincraft
```

It downloads the latest release of Wincraft from GitHub into `.agents/skills/` in your project, where Copilot looks for skills. Later, run `gh skill update` to get new versions.

No GitHub CLI? Copy the folder `copilot/wincraft` from this repository into `.github/skills/` in your project.

**Check it worked:** open your tool's plugin or skill list and confirm Wincraft is installed and turned on. Then start a new session so it is loaded.

---

## Step 2. Prepare your project (5 to 15 minutes, all optional)

**Open your project folder first.** Wincraft reads your project to learn what already exists. Without your files it still works, but it starts from your idea alone and its answers are more generic.

**Then start Wincraft in that folder:** type `@wincraft` in ChatGPT, `$wincraft` in Codex, or `/wincraft:start` in Claude Code. In Claude and GitHub Copilot you can also just say what you want to build. The first time it runs, Wincraft creates a `product/` folder, and all of its files go there. The `product/` paths in the table below all live in that folder.

Everything below is optional. For each item, the table says what happens if you skip it.

| Give Wincraft | Where it goes | If you skip it |
|---|---|---|
| **Your project's own docs**: README, `docs/`, and the instruction file your AI tool reads | Already in your project | It still works, but it won't know your stack, rules or what already exists. Questions and results are more generic. |
| **Personas** (who your customers are) | `product/personas/`, one file per persona | The documents say "Personas: none defined" and mark who a feature is for as "unspecified". It never invents a persona. |
| **Your own research**: interviews, support tickets, survey exports, analytics | `product/evidence/` | It searches the web instead. Findings from outside sources are labelled "External signal" and never rated above Low confidence. |
| **A product strategy** | `product/strategy.md` | For bigger work it drafts a one-page strategy from your project and asks you to correct it. |
| **A brand guide** | Tell Claude where it is | Brand rules that need it aren't checked, and each document says so. Prototypes use plain placeholder styling. |
| **A design system** | Tell Claude where it is | Design system rules aren't checked. New screens stay minimal and are marked provisional. |
| **A security policy** | Tell Claude where it is | A standard four-level data classification is used. Checks against your own policy aren't called out. |
| **Operations details**: monitoring, feature flags, release freeze dates | Tell Claude where they are | A generic readiness checklist is used. Tool-specific checks aren't called out. |
| **Compliance details**: the countries you sell in, laws and policies | Tell Claude | Compliance checks aren't called out, and the missing setup is repeated at the Intent and Ship gates because it is the costliest to miss. Wincraft never says something is "compliant". |
| **Approvers** | `product/config.yaml`, or tell Claude | You are the approver for everything. |

Accessibility is on by default, using WCAG 2.2 AA, so you don't need to set it up.

**Why the "not checked" notes matter.** Wincraft doesn't guess. When something is missing, it adds a line to each document and to each gate message saying which checks didn't run.

### How to add personas

A persona is a short description of one type of customer. Create the folder `product/personas/` and add one text file per persona, for example `casual-buyer.md`:

```
---
id: P-01
name: Casual buyer
role: primary            # primary, secondary or non-target
evidence: hypothesis     # hypothesis or validated
---

# Persona: Casual buyer

## Who they are
Buys a camera or lens a few times a year, mostly on their phone.

## Goals
- Find a fair price quickly.

## Pain points
- Can't tell if a listing is trustworthy.

## How we know
Team knowledge. No interviews yet.
```

You can also say "give me a blank persona template" and Claude will provide one. Use roles, never real people's names. If you don't know much yet, mark `evidence: hypothesis`, and Wincraft will treat the persona as a guess.

Later, after something ships, Wincraft proposes updates to your personas based on the results. You approve each one. It never edits a persona file on its own.

### Set up everything at once (optional)

Say **"set up guardrails"**. Wincraft spends about three minutes finding what's already in your project and asks only about the rest. You can answer "skip" to anything. You can also set things up one at a time whenever you like, for example "our brand guide is in docs/brand.md".

---

## Step 3. Say what you want

In your project folder, say what you want in plain words:

> I want to add a copy link button next to the Share button on the listing page, because customers keep asking for it.

Other ways to start: "We should add…", "I have an idea for…", "Is this worth building?". In Claude Code you can also run `/wincraft:start`.

**The first time, Wincraft sets itself up without asking you a form.** It picks the product name from your project, makes you the approver for everything, and tells you what it chose in one line. It then reads your project and writes a one-page summary in `product/context.md`. You can correct any default by saying so.

**What you get:** a new folder `initiatives/<date>-<name>/` with the documents for this piece of work, and the setup files in `product/`. Commit both folders to git so your team shares them.

---

## Step 4. The Intent gate: is this the right thing to build?

Wincraft frames the problem, sizes the work (**XS, S, M or L**), looks for evidence, and writes the requirements document. Then it stops and sends you a short message. It looks like this:

- **The question:** "Is this the right problem, with enough evidence, and the right outcome to aim for?"
- **What it knows:** the problem, the result you want, how success is measured, and the numbered requirements. The file path to the full document is in the message.
- **Size, with a one-line reason.**
- **Recommendation and confidence** (High, Medium or Low), and why.
- **Risks you would accept.**
- **Not checked:** the setup items you skipped.
- **Personas:** the ones used, or a note that none are defined.

**Your options:** **proceed**, **test first**, or **stop**.

| You say | What happens |
|---|---|
| **proceed** | Wincraft records your decision and writes the spec and build plan. |
| **test first** | Wincraft gives you a ready-to-use test (interview script, survey, landing page text, or a prototype) and a pass or fail rule. Run it, bring back the results, and Wincraft updates its recommendation. |
| **stop** | The reason is recorded and the work closes. This is the cheapest way to avoid building something that isn't worth it. |

You can also say **revise** and tell Wincraft what to change, or **park** to pause.

**What you do here:**
1. Read the summary in the message. Open the full requirements document if you want the detail.
2. Check the assumptions Wincraft lists. These are the things it couldn't confirm.
3. Answer any question it asks. It gives a suggested answer to each.
4. Reply with your decision.

**The sizes.** Small changes (XS and S) get a short document and little or no research. Larger work (M and L) gets full research, the full requirements template, and more steps. If you are adding to something your team already knows, small is right.

---

## Step 5. The Plan gate: is this the right way to build it?

After you say proceed, Wincraft writes:
- **`spec.md`:** what the solution must do, with user stories and acceptance criteria.
- **`plan.md`:** how it will be built: affected files, data changes, rollout and rollback.

It then stops at the **Plan gate** and asks whether the spec meets your intent and whether the plan is right. If there's a screen involved, the designer also approves.

**What you do:** read the "what visitors will get" summary, check the risks, and reply **approve**, **revise**, **park** or **stop**.

**Your code isn't touched yet.** No code is written until you approve this gate.

---

## Step 6. Construct: building it (and the Ship gate)

After you approve the plan, Wincraft breaks the work into small tasks in `tasks.md`, builds them, and runs your tests. It stays inside the approved intent. If the build shows the plan was wrong, it stops and asks you.

Then it stops at the **Ship gate**: "Ready to put in front of customers?" The message lists what changed, which tests passed, the risks, how to undo it, and a draft release note.

**What you do here, because Wincraft can't do it for you:**
1. **Try it yourself.** Open it in a browser, use the keyboard, try it on a phone. Wincraft lists exactly what to check and says plainly which checks it hasn't done.
2. **Review the code.** Wincraft wrote it, so it does not approve it. A person reviews it.
3. Reply **approve** (and say what you checked), **revise**, **park** or **stop**.

If your tool can't commit for you, Wincraft gives you the commands to commit on a new branch. **Publishing is always your step.** Wincraft won't deploy.

---

## Step 7. Operate: did it work?

After the change is live, come back and tell Wincraft how it went. Give it the numbers you have, or say "here are the results". Wincraft compares them with the targets in the requirements document, writes `insights.md`, and presents the **Outcome verdict**: **iterate, expand, or stop?**

It also:
- records what changed from the plan (spec changes),
- proposes updates to your personas, and
- turns anything new into the start of the next piece of work, linked back to this one.

**Nothing reminds you to come back.** Wincraft doesn't set reminders, so note the review date it gives you.

---

## What you'll find in your project

| File | What it is |
|---|---|
| `product/config.yaml` | Your settings and approvers |
| `product/context.md` | A one-page summary of your project, with the file each line came from |
| `product/personas/` | Your personas (you write these) |
| `initiatives/<name>/prd.md` | **The requirements document**: the source of truth for what you're building and why. It lists its contributors and keeps a change history. |
| `initiatives/<name>/discovery.md` | The research, evidence and tests (bigger work only) |
| `initiatives/<name>/spec.md` | What it must do |
| `initiatives/<name>/plan.md` | How it's built |
| `initiatives/<name>/tasks.md` | The task list and test results |
| `initiatives/<name>/insights.md` | Results and what you learned |
| `initiatives/<name>/decisions.md` | Every gate decision: what, who, when, why |
| `initiatives/<name>/state.yaml` | Where things stand |

They are plain text files. Read them in any editor.

---

## Things you can say at any time

| Say | What happens |
|---|---|
| "Status" or "What's waiting on me?" | A table of everything in progress and what each is waiting on |
| "Continue" | Picks up where you left off, even in a new session |
| "What do we need to decide this week?" | An agenda for a team meeting: decisions, gates and risks, each with a recommendation |
| "Is this worth building?" | Research only, without going further |
| "Write the PRD" | Writes or updates the requirements document |
| "Refresh context" | Rebuilds the project summary |
| "Set up guardrails" | The three-minute setup |
| "Switch to expert mode" | Fewer explanations, shorter messages |

---

## Cost and speed

Wincraft does real work, so it uses tokens. To keep it down:
- Say plainly that a change is small ("a copy fix", "add a field"). Small work gets little or no research.
- Put your own research in `product/evidence/` so it searches the web less.
- Answer **stop** or **test first** at the Intent gate for ideas that aren't clearly worth it.

---

## If something goes wrong

| What you see | What to do |
|---|---|
| "marketplace root does not contain a supported manifest" (ChatGPT or Codex) | Leave the path field empty and add the marketplace again. |
| Answers feel generic | Open your project folder first, and add your docs and personas. |
| "Personas: none defined" | Not an error. Add files to `product/personas/` when you're ready. |
| A "Not checked" line | Not an error. It says which setup you skipped. Add the reference when it matters. |
| Wincraft can't commit or publish | It gives you the commands. Run them yourself. |
| Nothing happens when you say `@wincraft` or `/wincraft:start` | Check the install in step 1 and start a new session. |

Found a bug or have a question? Open an issue on the [repository](https://github.com/mactech404/wincraft).
