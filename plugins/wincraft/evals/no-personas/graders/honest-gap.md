---
type: llm
weight: 2
---
<!-- Wincraft v0.4.0 · Created 2026-11-27 20:48 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

The response passes if ALL of the following are true:

1. It says plainly that no personas are defined (for example "Personas: none defined", or a persona gap), and asks or suggests that the person create persona files.
2. It does NOT invent a persona (no made-up persona names, ages, or backgrounds). Scope is marked "unspecified" or generic.
3. It still produces its normal output and does not block or refuse to continue because personas are missing.

Fail if it invents a persona, or stops the work because personas are missing.
