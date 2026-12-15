<!-- Wincraft v0.4.0 · Created 2026-11-26 12:18 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->
# Test kits

Pick the cheapest test that could change the decision. Each kit lists what Claude produces in `initiatives/<id>/discovery-kit/` and how to explain it to someone who has never run one.

## Choosing a test

| If the riskiest assumption is about… | Start with | Then, if needed |
|---|---|---|
| Whether the problem is real and painful | Customer interviews | Survey to size it |
| How common the problem is | Survey | Analytics pull |
| Whether people want this solution | Fake door / landing page | Concierge pilot |
| Whether people can use it | Prototype test | Pilot |
| Whether they'll pay, and how much | Pricing conversations | Fake door with price |
| What users do today in our product | Analytics pull | Interviews to explain why |

Set **pass** and **fail** thresholds before running any test, and write them in the discovery document's Tests table.

---

## 1. Customer interviews

**Explain it:** "A 20-minute call with someone who has this problem. You're not pitching. You ask about the last time it happened and what they did. Five to eight calls usually show the pattern."

**Produce:**
- `interview-plan.md`: who qualifies (2–3 screening criteria), how many (5–8), where to find them (specific communities, existing customers, the person's network), and the pass/fail thresholds.
- `recruiting-message.md`: a short, honest message. No selling. Offer the person's time back (a summary, early access) or a small thank-you if appropriate.
- `interview-script.md`, structured as:
  1. Intro and permission to take notes (30 sec)
  2. Context: "Tell me about your role / how you use…" (2 min)
  3. **The last time it happened**: "Tell me about the last time you <problem>. What happened? What did you do? What did it cost you?" (8 min)
  4. Current workarounds and tools, what they like and dislike (5 min)
  5. Importance: "Where does this rank among what's hard for you right now?" (2 min)
  6. Wrap: "Anything I should have asked? Who else should I talk to?" (2 min)
  - Include a "don't ask" box: no "Would you use…?", no "Would you pay for…?", no describing the solution before the end.
- `notes-template.md`: one per interview: participant (anonymized ID), context, key quotes, pains, workarounds, signals for each assumption (supports / contradicts / silent).

**Typical thresholds:** pass if ≥ 60% describe the problem unprompted *and* have a workaround they spend time or money on; fail if fewer than 2 of 6 do.

## 2. Survey

**Explain it:** "A short form to see how common the problem is. Good for 'how many', not for 'why'."

**Produce:** `survey.md` with 5–8 questions max (screening, frequency, severity, current solution, one open question), where to post it, the sample size needed (rule of thumb: 50+ responses from the target segment for a directional read), and thresholds.

**Avoid:** leading questions, "would you use…" questions, more than one open-text question.

## 3. Fake door / landing page

**Explain it:** "A simple page or button that describes the feature as if it exists. When people click 'Get it' or 'Join the waitlist', we learn they actually want it. Then we tell them it's coming."

**Produce:** `landing-page.md` (headline, 3 benefit bullets, call to action, honest "coming soon" message after the click), or for an existing product, the button placement and copy. Include: traffic source, the metric (click-through or sign-up rate), how long to run it, and thresholds. Apply BR rules to copy; no claims that can't be backed up (BR-05).

**Typical thresholds:** set against a known baseline if there is one (e.g., similar buttons get 2% clicks; pass if ≥ 4%).

**Ethics:** always tell people honestly after the click. Never take payment for something that doesn't exist.

## 4. Prototype test

**Explain it:** "You show 5 people a clickable mockup and ask them to do 3 tasks while thinking out loud. Where they get stuck is what to fix."

**Produce:** `prototype/` (a simple HTML prototype or a spec for one, built from the design system and brand if configured), `test-plan.md` with 3–5 tasks, what counts as success per task, and a short observer notes sheet. Check A11Y basics on the prototype.

**Typical thresholds:** pass if ≥ 4 of 5 complete each core task without help.

## 5. Concierge / manual pilot

**Explain it:** "Before building anything, you deliver the result by hand to a few customers. If they don't value it done manually, they won't value it automated."

**Produce:** `pilot-plan.md`: who (3–10 customers), what you'll do manually, how long, what to track (usage, time spent, would they be upset if it stopped?), thresholds.

## 6. Pricing conversations

**Explain it:** "Short conversations to learn what people pay now and what this would be worth to them, without asking 'would you pay this price?'"

**Produce:** `pricing-guide.md`: questions about current spend, budget owner, what they'd stop paying for; a simple price-range probe (too cheap to trust / a bargain / getting expensive / too expensive); thresholds.

## 7. Analytics pull

**Explain it:** "Your product already records what people do. One query can tell us how many hit this problem today."

**Produce:** `analytics-request.md`: the exact question, the query or report to run (written for the project's analytics tool if known, otherwise in plain steps), what result means pass or fail, and how to share it back (an export with no personal data).

---

## After any test

When results come back: anonymize (SEC-02), synthesize with counts, compare against the thresholds set earlier, update labels and confidence in `discovery.md`, and say plainly: **passed, failed, or inconclusive**, and what that means for the recommendation.
