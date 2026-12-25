<!-- Wincraft v0.4.0 · Created 2026-11-27 21:13 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License · Wincraft file credit: do not copy this comment into generated documents -->
# How to read and write a Wincraft PRD

*Reference for the define skill and for people. Do not copy this into generated PRDs.*

**Read this first**

- **This PRD is generated from approved discovery, not written from scratch.** The define skill fills sections 1 to 3 from `discovery.md`, then drafts the rest for the owner to review. Edit freely; the skill keeps the links intact.
- **Right-size it.** A capability should be about 3 to 6 months of work or less. If it's bigger, split it into separate capabilities. For a small enhancement, use the amendment form (section 4A) and mark sections that don't apply as "N/A because…".
- **Fidelity follows timing.**

  | Later than next quarter: directional | Delivering now: committed |
  |---|---|
  | Ranges with confidence, quarter-level dates, named gaps with owners. Sharpen as you learn. | Firm date, validated business case, baselines in hand, dependencies committed. |

- **Link, don't paste.** The PRD is the synthesis. Research, designs, and the technical design live in their own files; link to them. Downstream, `spec.md` holds precise requirements, `plan.md` how it's built, and `tasks.md` the work items.
- **Label the evidence.** Every claim that a decision rests on carries one of these labels: **Customer evidence**, **External signal** (cited), **Team knowledge**, **Assumption**, **Recommendation**. Never present an assumption as a fact.
- **A living record of intent.** This PRD is the source of truth for what we're building and why, for people and assistants. When the build or production results change direction, update it as a new version; don't let it drift.
- **Name the contributors and the changes.** List everyone who worked on the PRD in the front matter, and add a row to section 11 for every version saying who changed what. The decisions table in section 10 stays for gate decisions.

**The thinking is the work. The document is the record, written so that people and AI assistants can both act on it.**

