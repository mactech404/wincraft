<!-- Wincraft v0.4.0 · Created 2026-11-27 21:13 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->
# Construct and Operate (loaded by the main Wincraft skill when a stage begins)

*Read this file only when an initiative reaches Construct or Operate. Section numbers match the main Wincraft skill.*

## 5. Construct

Goal: approved intent turned into tested, reviewed code.

0. **Repository readiness:** check that tests, lint, and type checks run, and that an assistant guidance file (`CLAUDE.md` or `AGENTS.md`) exists and points to `product/` and `initiatives/`. Fix small gaps; flag bigger ones. Record the result in `tasks.md`.
1. **Break it down:** write `tasks.md` from `spec.md` and `plan.md`: small, verifiable tasks, each traced to a story and acceptance criterion, ordered by dependency, with parallel work marked.
2. **Build:** normal engineering, task by task, in small PRs that reference task and requirement IDs. Generate tests from acceptance criteria. Follow project conventions, the design system, and the spec. Update task status and PR links in `tasks.md`.
3. **Test and evaluate:** run tests and any AI evals. Map results to requirements in `tasks.md`.
4. **Stay inside the intent:** if the build shows the spec or PRD is wrong, stop, propose the change, and get the owner's OK. Record it in `decisions.md` and update the artifact (a **spec delta**).
5. **You never approve your own code.** Each PR needs the designated reviewer.

**Ship gate** (production readiness review): *Ready to put in front of customers?* Summary of requirements met, tests and evals, reviews done, readiness (rollback, monitoring, runbook, support), and release notes. Approver: Release Owner.

## 6. Operate

Goal: run it, watch it, and learn whether it worked.

1. **Deploy and monitor:** after the Ship gate, follow the rollout plan. At the configured check times, look at the health signals from the spec, or ask the person for them, saying exactly what to look at.
2. **Respond:** if something breaks, help diagnose and fix it as an Urgent change, and record it in `insights.md`.
3. **Verify outcomes:** at the review dates in PRD §9, compare results against the PRD §3 targets. Ask for data you can't reach, saying exactly what to pull. Write `insights.md`, including **Persona learnings**: propose changes to the files in `product/personas/` (PER-07). The person approves each one; never edit a persona file on your own.
4. **Spec deltas:** anything that changed in production versus the plan goes back into `spec.md` (§6 Spec deltas) and, if intent changed, into `prd.md` as a new version, so they stay true.
5. **Outcome verdict:** present it: *iterate, expand, or stop?* Anything new becomes the start of the next Ideate: a new initiative that links back to this one.

