---
guardrail: SEC
name: Security & Privacy
version: 0.1
status: draft
owner_role: Security owner
---
<!-- Wincraft v0.4.0 · Created 2026-11-26 13:32 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

# SEC: Security & Privacy guardrail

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

Protect customer data, the product, and the company. It covers two things: what the **product** being built must do, and how the **workflow itself** (Claude and its skills) handles data and access while doing the work.

## 2. When it applies

- **Always:** the workflow rules (SEC-01 to SEC-05) apply to every initiative.
- **Product rules (SEC-06 onward)** apply when a requirement touches data, access, money, integrations, or infrastructure. Claude scans for these when framing the request and again when writing the PRD.

## 3. Sources of truth

| **Source** | **Examples** |
|---|---|
| Company security policy | Data classification, approved vendors, password and key rules |
| Data classification scheme | e.g., Public, Internal, Confidential, Restricted (personal or payment data) |
| Repo security tooling | Secret scanning, dependency scanning, static analysis configured in CI |
| Existing auth and permission model | Found by the technical design step in the codebase |

## 4. Rules

### Workflow (how Claude works)

| **ID** | **Rule** | **Level** | **Checked by** | **When** |
|---|---|---|---|---|
| SEC-01 🔒 | Nothing classified Internal or above (product plans, customer names, revenue, unreleased features) goes into web searches or other external services. External research uses generic terms. | Block | discovery, all skills | Every external call |
| SEC-02 🔒 | Personal data in interview notes, transcripts, support tickets, or analytics exports is removed or pseudonymized before it is saved to the initiative folder. | Block | discovery, operate | On import |
| SEC-03 🔒 | No secrets, credentials, tokens, or keys in any artifact, prompt file, or commit. | Block | all skills | Every write |
| SEC-04 🔒 | Claude acts with the least access needed and asks before any destructive action (deleting data, changing production, rotating keys, changing permissions). | Block | all skills | Every action |
| SEC-05 | Only approved integrations and connectors are used to reach company systems. | Block | start | Every integration |

### Product (what we build)

| **ID** | **Rule** | **Level** | **Checked by** | **When** |
|---|---|---|---|---|
| SEC-06 | Every new or changed data element is classified in `plan.md`, with where it is stored, who can access it, how long it is kept, and how it is deleted. | Block at the Plan gate | spec | Plan gate |
| SEC-07 | Personal data collected is the minimum needed for a stated purpose (data minimization). | Warn → Block at the Intent gate | define | Intent gate |
| SEC-08 | Authentication and authorization changes use the existing model; any new role, permission, or bypass is called out for review. | Block | spec | Plan gate |
| SEC-09 | A short threat model (what could go wrong, how it's prevented) is in `plan.md` whenever a trigger in §5 fires. | Block at the Plan gate | spec | Plan gate |
| SEC-10 | Data is encrypted in transit and at rest for anything Confidential or above. | Block | spec, code review | Plan gate, PR |
| SEC-11 | Input is validated and output is encoded at every trust boundary (forms, APIs, file uploads, webhooks). | Block | engineering, code review | PR |
| SEC-12 | New third-party libraries and services pass dependency and license checks, and new vendors handling data go through vendor review. | Block | engineering, spec | PR, Plan gate |
| SEC-13 | Security-relevant events (logins, permission changes, payments, data exports) are logged without logging the sensitive data itself. | Warn | spec | Plan gate |
| SEC-14 🔒 | CI security checks (secret scanning, dependency scanning, static analysis where configured) pass before merge; failures are never suppressed to get green. | Block | engineering | PR |
| SEC-15 🔒 | Urgent fixes (Urgent) still pass SEC-14 and code review. | Block | start | Ship gate |

## 5. Review triggers

| **Trigger** | **Routed to** |
|---|---|
| New personal, payment, health, or other Restricted data | Security owner + Compliance (CMP) |
| Changes to login, sessions, roles, or permissions | Security owner |
| New external integration, webhook, or vendor | Security owner |
| Public file uploads or user-generated content | Security owner |
| New public API or endpoint | Security owner |
| Data export, sharing, or deletion features | Security owner + Compliance |

## 6. In the artifacts

- **PRD §4 NFRs:** a security NFR whenever a trigger fires.
- **PRD §8 Risks:** open security questions with an owner.
- **Plan:** data classification table, access model, threat model (when triggered), logging plan.
- **Code review:** CI security results linked in the PR.

## 7. Exceptions

Only the Security owner can accept a security exception. It is time-bound (an expiry date), logged in `decisions.md`, and re-raised at the Outcome verdict.

## 8. Configuration

```yaml
security:
  status: configured          # configured | skipped | not_applicable (maintained by the skills)
  policy: ""                         # path or URL
  data_classes: [Public, Internal, Confidential, Restricted]
  restricted_data: [personal, payment, health, credentials]
  ci_checks: [secret_scan, dependency_scan, sast]
  vendor_review_required: true
```

## Setup: references and defaults

*How to add references: tell Claude in conversation, or paste the block from the Configuration section into `product/config.yaml` and fill it in. See "Setting up guardrail references" in `README.md` in this folder for how setup works.*

| **Reference** | **Config key** | **What to provide** | **Example** | **Default if not set** |
|---|---|---|---|---|
| Security policy | `security.policy` | Path or URL to the company policy | `docs/security/policy.md` | none |
| Data classes | `security.data_classes` | Your classification levels | `[Public, Internal, Confidential, Restricted]` | Those four |
| Restricted data | `security.restricted_data` | Data types that always trigger review | `[personal, payment, health, credentials]` | Those four |
| CI checks | `security.ci_checks` | Security checks that must pass | `[secret_scan, dependency_scan, sast]` | Whatever Claude finds in the CI config |
| Vendor review | `security.vendor_review_required` | Whether new vendors need review | `true` | `true` |

**What Claude asks:** "Is there a security policy or data classification I should apply? If not, I'll use a standard four-level classification. Give me a file or link, confirm the default, or say skip."

**If not set:** workflow rules SEC-01 to SEC-05 and the 🔒 rules always apply, and the default classification is used. Checks against a company policy or named vendor list are not called out.

**Notice shown in artifacts when not configured:**

> ⓘ **Security guardrail not configured.** Checks against your company security policy and vendor list were not checked and will not be called out in this content. To turn them on, add references in `product/config.yaml` or ask Claude to set up the security guardrail.
