---
guardrail: CMP
name: Corporate Compliance
version: 0.1
status: draft
owner_role: Compliance / Legal owner
---
<!-- Wincraft v0.4.0 · Created 2026-11-26 13:32 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

# CMP: Corporate Compliance guardrail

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

Make sure what we build meets the laws, regulations, contracts, and company policies that apply, and that the right expert sees it early. Claude cannot give legal advice or decide compliance. Its job is to **spot triggers early, gather the facts a reviewer needs, and keep the evidence of review**.

## 2. When it applies

- **Trigger scan at every step from framing to the Ship gate.** Most initiatives fire no triggers and pass straight through.
- **Always:** CMP-01 to CMP-03 (records, policy sources, no legal conclusions).

## 3. Sources of truth

Set per project. Claude uses only these; if none are configured, it flags triggers for human review rather than guessing.

| **Source** | **Examples** |
|---|---|
| Markets and jurisdictions | Countries and states where the product is offered |
| Applicable regimes | Privacy (e.g., GDPR, CCPA/CPRA), payments (PCI DSS), accessibility laws, consumer protection, sector rules |
| Company policies | Code of conduct, records retention, marketing approval, open-source policy, AI use policy |
| Contracts | Customer, partner, and vendor obligations (data processing agreements, SLAs) |
| Product-specific rules | e.g., for a marketplace: prohibited items, seller verification, auction and pricing rules, tax collection |

## 4. Rules

| **ID** | **Rule** | **Level** | **Checked by** | **When** |
|---|---|---|---|---|
| CMP-01 🔒 | Claude never states that something is compliant or legal. It reports triggers, facts, and questions for the reviewer. | Block | all skills | Always |
| CMP-02 🔒 | Every review is recorded: who reviewed, what version, outcome, conditions. | Block | start | On review |
| CMP-03 | Policy sources are cited by name and version when a rule is applied. | Warn | all skills | Always |
| CMP-04 | Personal data processing states its purpose and lawful basis, and supports access, correction, and deletion requests where the law requires it. | Block at the Intent gate | define | Intent gate |
| CMP-05 | Consent, notices, and privacy-policy changes are identified when data use changes, and shown in the UX spec. | Block at the Plan gate | define, spec | Intent gate, Plan gate |
| CMP-06 | Data retention and deletion periods follow the records policy and are set in `plan.md`. | Block at the Plan gate | spec | Plan gate |
| CMP-07 | Cross-border data transfers and new data processors are identified. | Block | spec | Plan gate |
| CMP-08 | Payments, pricing, fees, refunds, subscriptions, and auto-renewal follow consumer protection and payment rules; terms and pricing displays are reviewed. | Block | define | Intent gate |
| CMP-09 | Marketing claims, promotions, contests, and comparative advertising go to review (with BR-05). | Block | ship | Ship gate |
| CMP-10 | Open-source licenses of new dependencies fit the company's open-source policy. | Block | engineering | PR |
| CMP-11 | Products or features sold in a market meet its accessibility law (e.g., ADA, Section 508, European Accessibility Act) via A11Y. | Block at the Ship gate | ship | Ship gate |
| CMP-12 | Sanctions and export restrictions are considered when entering new markets or offering cross-border transactions. | Block | strategy, define | Intent gate |
| CMP-13 | Terms of service or user agreements are updated when user rights or obligations change. | Block | define, ship | Intent gate, Ship gate |
| CMP-14 | Product-specific rules from config (for example, prohibited listings or seller verification for a marketplace) are applied to requirements. | Block | define | Intent gate |

## 5. Review triggers

| **Trigger** | **Routed to** |
|---|---|
| New personal data, new purpose for existing data, or new data processor | Compliance (privacy) + Security |
| New market, country, or customer type (for example, consumers vs. businesses) | Compliance / Legal |
| Payments, fees, pricing, refunds, subscriptions, financial features | Compliance + Finance |
| Marketing claims, promotions, contests, or sweepstakes | Compliance / Legal + Brand |
| New outbound messages to users (email, push, SMS), or new reasons for sending them: marketing vs transactional, consent, unsubscribe | Compliance |
| Changes to terms, policies, or user agreements | Legal |
| AI features making decisions about people (credit, eligibility, pricing, moderation) | Compliance + see AI guardrail |
| Children or minors as possible users | Compliance / Legal |
| Anything in a regulated sector set in config | Compliance |

## 6. In the artifacts

- **Discovery, strategy fit:** markets and any market-entry compliance flags.
- **PRD §8 Risks:** compliance triggers with owners; **PRD §6 Dependencies:** reviews needed and by when.
- **Plan:** retention, processors, data locations.
- **decisions.md:** each review outcome and conditions.

## 7. Exceptions

Only the Compliance / Legal owner can accept a compliance risk. Claude records it and re-raises it at the Outcome verdict.

## 8. Configuration

```yaml
compliance:
  status: configured          # configured | skipped | not_applicable (maintained by the skills)
  markets: []                   # e.g., [US, CA, EU]
  regimes: []                   # e.g., [GDPR, CCPA, PCI_DSS, EAA]
  policies: {}                  # name: path or URL
  product_rules: ""             # path to product-specific rules
  sector: ""                    # e.g., fintech, health, marketplace
  open_source_policy: ""
```

## Setup: references and defaults

*How to add references: tell Claude in conversation, or paste the block from the Configuration section into `product/config.yaml` and fill it in. See "Setting up guardrail references" in `README.md` in this folder for how setup works.*

| **Reference** | **Config key** | **What to provide** | **Example** | **Default if not set** |
|---|---|---|---|---|
| Markets | `compliance.markets` | Countries or regions you operate in | `[US, CA, EU]` | none |
| Regimes | `compliance.regimes` | Laws and standards that apply | `[GDPR, CCPA, PCI_DSS, EAA]` | none |
| Policies | `compliance.policies` | Company policies by name | `retention: docs/policies/retention.md` | none |
| Product rules | `compliance.product_rules` | Product-specific rules | `docs/rules/prohibited-items.md` | none |
| Sector | `compliance.sector` | Regulated sector, if any | `marketplace`, `fintech` | none |
| Open-source policy | `compliance.open_source_policy` | Allowed licenses | `docs/policies/oss.md` | none |

**What Claude asks:** "Which countries do you sell in, and are there laws, industry rules, or company policies I should check against, such as privacy, payments, or rules about what can be listed? Give me what you have, or say skip."

**If not set:** compliance triggers and review routing are not called out. CMP-01 (Claude never states something is compliant) and CMP-02 (record any review that does happen) still apply. Because this guardrail is often the costliest to miss, Claude repeats the not-configured notice at every Intent and Ship gate summary, not just at the top of the artifact.

**Notice shown in artifacts when not configured:**

> ⓘ **Compliance guardrail not configured.** Compliance triggers, regime and market rules, and review routing were not checked and will not be called out in this content. To turn them on, add references in `product/config.yaml` or ask Claude to set up the compliance guardrail.
