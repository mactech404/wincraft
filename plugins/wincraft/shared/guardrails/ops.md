---
guardrail: OPS
name: Operations
version: 0.1
status: draft
owner_role: Operations / on-call owner
---
<!-- Wincraft v0.4.0 · Created 2026-11-26 13:32 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

# OPS: Operations guardrail

**Contents**

- 1\. Purpose
- 2\. When it applies
- 3\. Sources of truth
- 4\. Rules
- 5\. Review triggers
- 6\. In the artifacts
- 7\. Exceptions
- 8\. Configuration
- Setup: references and defaults


## 1. Purpose

Make sure what we ship can be run, watched, rolled back, and supported from day one. Operational readiness is designed in `plan.md` and confirmed before release, not discovered during the first incident.

## 2. When it applies

- **Always:** any change that reaches production.
- **Depth scales with size:** XS needs a rollback note; size S and up need the full readiness check; Urgent uses the expedited path in §4.

## 3. Sources of truth

| **Source** | **Examples** |
|---|---|
| Service catalog / ownership | Which team owns which service |
| Observability stack | Logging, metrics, tracing, alerting tools in use |
| Deployment tooling | CI/CD pipeline, feature flag system, environments |
| Service level objectives | Existing SLOs for affected services |
| Support model | Who answers customers, where known issues are tracked |

## 4. Rules

| **ID** | **Rule** | **Level** | **Checked by** | **When** |
|---|---|---|---|---|
| OPS-01 | Every affected service has a named owner in `plan.md`. | Block at the Plan gate | spec | Plan gate |
| OPS-02 | NFRs state availability and performance targets for user-facing paths, using existing SLOs where they exist. | Warn at the Intent gate | define | Intent gate |
| OPS-03 | `plan.md` lists the logs, metrics, and alerts needed to know the feature is healthy, and the dashboard where they appear. | Block at the Plan gate | spec | Plan gate |
| OPS-04 | The success metrics in PRD §3 are instrumented before release, so the Outcome verdict has data. | Block at the Ship gate | engineering, ship | Ship gate |
| OPS-05 🔒 | Every release has a rollback plan. Risky changes ship behind a feature flag or staged rollout. | Block | spec, ship | Plan gate, Ship gate |
| OPS-06 | Database and data migrations are backward compatible, reversible or with a tested restore, and run separately from code deploys where possible. | Block | spec, engineering | Plan gate, PR |
| OPS-07 | A short runbook covers: what the feature does, how to tell it's broken, how to disable it, how to roll back, who to call. | Block at the Ship gate (size S and up) | ship | Ship gate |
| OPS-08 | Support is ready: known limitations, FAQ, and how to escalate are shared with whoever answers customers. | Warn | ship | Ship gate |
| OPS-09 | Expected load and cost are estimated for anything that adds infrastructure, third-party usage, or AI model calls, with a budget alert. | Warn | spec | Plan gate |
| OPS-10 | Releases respect the project's change freeze windows and deploy schedule. | Block | ship | Ship gate |
| OPS-11 | After release, Claude checks the health signals from OPS-03 at the agreed interval and reports anomalies. | Warn | ship, operate | Post-release |
| OPS-12 | Every production incident tied to the initiative gets a blameless post-incident review, linked from the Outcome verdict. | Warn | operate | After incident |

### Expedited path (Urgent)

Fix, test, code review, security checks, and a rollback plan are still required. Runbook and support updates may follow within an agreed time (default 2 business days) and are tracked as open items.

## 5. Review triggers

| **Trigger** | **Routed to** |
|---|---|
| New service, queue, database, or infrastructure | Operations owner |
| Change to a service with an SLO | Operations owner |
| Data migration on production data | Operations owner + Engineering Lead |
| Release during a freeze window | Release Owner + Operations owner |

## 6. In the artifacts

- **PRD §4 NFRs:** availability and performance targets.
- **PRD §9 Rollout plan:** flags, staged rollout, rollback.
- **Plan:** owners, observability plan, migration plan, cost estimate.
- **Release:** runbook link and readiness checklist in the Ship gate summary.

## 7. Exceptions

The Operations owner can accept shipping without part of the readiness checklist, with a due date for the missing item. OPS-05 has no exceptions.

## 8. Configuration

```yaml
operations:
  status: configured          # configured | skipped | not_applicable (maintained by the skills)
  service_catalog: ""
  observability: ""          # e.g., tool names or dashboard base URL
  feature_flags: ""          # flag system in use
  freeze_windows: []         # e.g., ["2026-12-20..2027-01-02"]
  runbook_dir: docs/runbooks/
  post_release_checks: [1h, 24h, 7d]
  expedited_followup: 2bd
```

## Setup: references and defaults

*How to add references: tell Claude in conversation, or paste the block from the Configuration section into `product/config.yaml` and fill it in. See "Setting up guardrail references" in `README.md` in this folder for how setup works.*

| **Reference** | **Config key** | **What to provide** | **Example** | **Default if not set** |
|---|---|---|---|---|
| Service catalog | `operations.service_catalog` | Where service ownership is listed | `docs/services.md` | Owners asked per initiative |
| Observability | `operations.observability` | Logging, metrics, alerting tools | `Datadog`, dashboard URL | Generic checklist |
| Feature flags | `operations.feature_flags` | Flag system in use | `LaunchDarkly`, `env flags` | Detected from repo if present |
| Freeze windows | `operations.freeze_windows` | Dates releases are blocked | `["2026-12-20..2027-01-02"]` | none |
| Runbook folder | `operations.runbook_dir` | Where runbooks live | `docs/runbooks/` | `docs/runbooks/` |
| Post-release checks | `operations.post_release_checks` | When Claude checks health | `[1h, 24h, 7d]` | `[1h, 24h, 7d]` |

**What Claude asks:** "How do you run things in production? Tell me your monitoring tool, how you do feature flags, and any release freeze dates, or say skip and I'll use a generic readiness checklist."

**If not set:** the generic readiness checklist (owners, rollback, runbook, metrics instrumented) still applies, and OPS-05 (rollback) is always on. Tool-specific checks, freeze windows (OPS-10) and post-release health checks (OPS-11) are not called out.

**Notice shown in artifacts when not configured:**

> ⓘ **Operations guardrail not configured.** Tool-specific operations checks, freeze windows and post-release health checks were not checked and will not be called out in this content. To turn them on, add references in `product/config.yaml` or ask Claude to set up the operations guardrail.
