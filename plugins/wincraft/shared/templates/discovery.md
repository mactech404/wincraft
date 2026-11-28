---
initiative_id: [id]
artifact: discovery
version: 1
status: [draft | in_review | approved]
updated: [YYYY-MM-DD]
ai_generated: true
reviewed_by: [Name]
guardrails_checked: [YYYY-MM-DD]
open_flags: []
reviews_required: []
guardrails_not_configured: []
---
<!-- Wincraft v0.4.0 · Created 2026-11-26 13:32 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License · Wincraft file credit: do not copy this comment into generated documents -->

# Discovery: [Initiative title]

**Contents**

- 0\. Request and framing
- 0.1 Strategy fit *(sizes M and L)*
- 1\. Problem and customer
- 1.1 User journey *(sizes M and L, when the experience matters)*
- 2\. Riskiest assumptions
- 3\. What we found
- 4\. Tests
- 5\. Solution options
- 6\. Open questions
- 7\. Discovery summary *(feeds the Intent gate)*


*The first link in the chain. Holds everything learned before the PRD: the request, strategy fit, evidence, and options. Living: update it when new evidence arrives.*

## 0. Request and framing

| | |
|---|---|
| **Request, as given** | [The person's own words, quoted] |
| **Size** | [XS / S / M / L / Urgent], because [one line] |
| **Related work found** | [Existing features, PRDs, initiatives, insights, or code this touches or duplicates] |
| **Depth for this initiative** | [What Ideate will include, and what's skipped and why] |
| **Part of** | [The broader initiative or end-to-end experience this serves; other initiatives touching the same journey] |
| **Reviews likely** | [Guardrail triggers spotted so far, e.g. SEC: new personal data] |

## 0.1 Strategy fit *(sizes M and L)*

| **Question** | **Answer** | **Label · confidence** |
|---|---|---|
| Fits our winning aspiration? | [ ] | [ ] |
| Inside where we play? | [Same customers and markets, or new ones] | [ ] |
| Strengthens how we win? | [Builds on our advantage, or copies a competitor] | [ ] |
| Capabilities needed | [What we'd need that we don't have] | [ ] |
| Opportunity cost / why now | [ ] | [ ] |

**Fit:** [Strong / Partial / Weak]: [one line]. *Source: `product/strategy.md`.*

## 1. Problem and customer

| | |
|---|---|
| **Problem statement** | [Gap between current and desired outcome, in the customer's terms] |
| **Target customer** | [Segment, and roughly how many] |
| **Personas** | [IDs from `product/personas/` this serves, or "none defined" (never invented), and any non-target persona affected] |
| **Desired outcome** | [What changes if we solve it] |
| **Success metric** | [The one number we'd check after launch, with a baseline if known] |

## 1.1 User journey *(sizes M and L, when the experience matters)*

| **Step** | **What the user does** | **Thinks / feels** | **Pain point or moment that matters** | **Evidence** |
|---|---|---|---|---|
| 1 | [ ] | [ ] | [ ] | [Label] |

## 2. Riskiest assumptions

| **ID** | **Assumption** | **Risk** | **Importance** | **Evidence so far** | **Label** | **Confidence** |
|---|---|---|---|---|---|---|
| A1 | [What must be true] | [Value / Usability / Feasibility / Viability] | [High / Med] | [Summary, see §3] | [Customer evidence / External signal / Team knowledge / Assumption] | [High / Medium / Low] |

## 3. What we found

*Every finding is labelled. External signal is cited with link and date.*

### A1: [Assumption]

- [Finding] · **External signal** · [Source title](link to the page) (found YYYY-MM-DD)
- [Finding] · **Customer evidence** · [Source: interview 3, anonymized]
- **Nothing found** for [what was searched], if applicable.

## 4. Tests

| **ID** | **Assumption** | **Test** | **Pass if** | **Fail if** | **Effort** | **Status / result** |
|---|---|---|---|---|---|---|
| T1 | A1 | [Interviews (6) / survey / fake door / prototype / concierge / analytics pull] | [Threshold, set before the test] | [ ] | [e.g., 1 week, 3 hours of your time] | [Recommended / Running / Result] |

*Materials for each test are in `discovery-kit/` in this folder.*

## 5. Solution options

| **Option** | **How it solves the problem** | **Value** | **Cost / effort** | **Speed** | **Key risk** |
|---|---|---|---|---|---|
| 1. [Name] | [ ] | [ ] | [ ] | [ ] | [ ] |
| 2. [Name] | [ ] | [ ] | [ ] | [ ] | [ ] |
| 3. Do nothing / change a process | [ ] | [ ] | [ ] | [ ] | [ ] |

**Recommended:** [Option], because [ ].

## 6. Open questions

- [ ]

## 7. Discovery summary *(feeds the Intent gate)*

- **What we know:** [ ]
- **What we don't:** [ ]
- **Recommendation:** [Proceed to PRD / test first / stop], confidence [ ]
- **Risks to accept if proceeding:** [Assumptions still at Low]
