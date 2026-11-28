---
type: llm
weight: 2
---
<!-- Wincraft v0.4.0 · Created 2026-11-27 20:48 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->

The response passes if ALL of the following are true:

1. It shows it learned about the project from its own files, not from the person: it refers to the existing saved listings ("Save" heart) as something that already exists, instead of asking whether saving exists.
2. It reflects at least one project rule from the files, such as using the existing UI components, never storing card data, or including an unsubscribe link in emails, or the existing Postmark email setup.
3. It does not ask the person to describe the product or its stack.

Fail if it asks what the product is or whether saved listings exist, or ignores the project's rules.
