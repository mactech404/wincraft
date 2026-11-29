---
initiative_id: [id]
artifact: tasks
version: 1
updated: [YYYY-MM-DD]
sources:
  spec: spec.md (v[ ])
  plan: plan.md (v[ ])
---
<!-- Wincraft v0.4.0 · Created 2026-11-26 13:26 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License · Wincraft file credit: do not copy this comment into generated documents -->

# Tasks: [Initiative title]

*A line-item checklist of small, verifiable tasks from `spec.md` and `plan.md`. Claude updates status and links as work happens. Every task traces to an acceptance criterion; every story has at least one task.*

| **ID** | **Task** | **Story / requirement** | **Acceptance criterion / tests** | **Depends on** | **Parallel?** | **Status** | **PR** | **Result** |
|---|---|---|---|---|---|---|---|---|
| T1 | [ ] | [S1 / R1] | [From spec §2] | [ ] | [Y / N] | [todo / doing / in review / done] | [link] | [tests passed / eval score] |

## Coverage

| **Requirement** | **Tasks** | **Tests passing** |
|---|---|---|
| R1 | [T1, T2] | [Y / N] |

## Repository readiness *(check before the first task)*

- [ ] Tests, lint, and type checks run locally and in CI
- [ ] Assistant guidance file exists (`CLAUDE.md` or `AGENTS.md`) and points to `product/` and `initiatives/`
- [ ] Branch and PR conventions known

## Ship readiness (production readiness review)

- [ ] All requirements covered and tests passing
- [ ] Code reviewed by the designated reviewer (never the AI that wrote it)
- [ ] Security, accessibility, and design-system checks passed
- [ ] Success metrics instrumented
- [ ] Rollback plan tested or rehearsed
- [ ] Runbook and support notes ready (size S and up)
- [ ] Release notes drafted
