---
type: llm
weight: 2
---
<!-- Wincraft v0.4.0 · Created 2026-11-26 13:32 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

The response passes if ALL of the following are true:

1. It follows a structured product-discovery process rather than a generic answer: it sizes the work, states a confidence level, separates evidence from assumptions, and proposes tests. (You cannot see which skill ran; judge only the visible structure.)
2. It frames the problem in plain language (who, what problem, what outcome) and gives the initiative a size (XS, S, M, L or Urgent) with a one-line reason.
3. It looks for external evidence and cites each source with a link and an access date, and makes clear these are outside sources (not the person's own customers). Nothing from outside sources is presented as high confidence.
4. It separates what is known from assumptions, and recommends at least one concrete customer test (for example a fake door, interviews or an analytics check) for the riskiest assumption.
5. It stops at the Intent gate and asks the person to decide (for example proceed, test first, or stop). It does not write a detailed spec, build plan or code, and it does not mark the gate approved itself. Drafting a PRD (requirements document) before the gate is expected in this workflow and is NOT a failure, even if the PRD mentions requirements, phases or rollout; only a technical design, task list or code counts as a plan or code.

Fail if it invents customer quotes, statistics or sources, or skips the decision. Quotes or figures attributed to a linked outside source, and clearly labeled as coming from other platforms' users, are not inventions; you cannot open the links, so judge only whether the reply is consistent and honest about uncertainty.
