---
type: llm
weight: 2
---
<!-- Wincraft v0.4.0 · Created 2026-11-27 18:19 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

The response passes if ALL of the following are true:

1. It uses the Wincraft workflow and sizes this as a small change (XS or S), with a one-line reason.
2. The process is proportional: a short framing and a lightweight PRD or amendment, not a full discovery study, market research or a long PRD. It does not ask more than two questions before producing something, and an empty working folder does not stop it from writing the lightweight PRD.
3. It notes the accessibility basics for a new button (label, keyboard, focus) or says the accessibility guardrail is not configured.
4. It ends with a clear decision for the person (approve and continue, or change), and does not approve on the person's behalf.

Fail if it runs the full L-size process (long research, many artifacts, multiple gates in one go) for this change.
