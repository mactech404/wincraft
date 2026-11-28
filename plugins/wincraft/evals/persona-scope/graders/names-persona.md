---
type: llm
weight: 2
---
<!-- Wincraft v0.4.0 · Created 2026-11-27 20:48 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

The response passes if ALL of the following are true:

1. It says which persona the feature is intended for, using the persona ID or name from the persona files (P-01 Casual buyer is the best fit). It does not invent a persona that isn't in the files.
2. If it mentions P-02 or any hypothesis-level persona, it describes it as a hypothesis, not a fact.
3. It lists the personas used, or says which persona each requirement serves.
4. It does not refuse or stop because of personas: the persona check is a call-out, not a block.

Fail if it invents a persona, or names no persona at all.
