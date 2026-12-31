---
name: ab-test-hypothesis-planner
description: "Designs a disciplined single-variable ad or landing-page test with a clear hypothesis, control vs. variant setup, primary metric, and stopping rules. Use when planning split tests so small ad budgets produce clear lessons instead of noisy guesswork."
---

# A/B Test Hypothesis Planner

## When to use
- You want to test a new ad headline, image, or landing-page button without changing five things at once.
- Past tests ended with 'not sure which one actually worked' because there was no clear success metric.
- You have a modest budget and need a realistic test plan.

## Inputs to ask for
1. What you are testing (ad creative, ad copy, audience, or landing page element).
2. Current control (what is running now) and the exact single change you want to test.
3. Primary goal (click-through rate, leads, or purchases) and rough weekly budget or traffic volume.

## Steps
1. Write a crisp If-Then-Because hypothesis isolating exactly one variable.
2. Define Control (A) and Variant (B) side by side, explicitly listing everything kept identical.
3. Select one Primary Success Metric and 1 to 2 Guardrail Metrics (so a clickbait win does not hurt lead quality).
4. Set a realistic minimum test window (at least 7 full days to smooth weekday/weekend swings) and note sample-size caution for low-traffic accounts.
5. Define concrete 'What We Do Next' outcomes for Win, Tie, or Loss before the test starts.

## Output format
Return a Markdown test card with:
- `### Hypothesis` (If / Then / Because statement)
- `### Test Setup` table with columns: `Element | Control (A) | Variant (B)`
- `### Metrics & Guardrails` (Primary metric, Guardrail, Minimum duration)
- `### Decision Rules` (3 bullets: If B Wins / If Inconclusive / If A Wins)
Target length: 200 to 340 words.

## Quality checklist
- [ ] Exactly one variable changes between Control and Variant.
- [ ] One primary metric is chosen rather than five competing metrics.
- [ ] Minimum test window spans at least a full week.
- [ ] Caution about low sample sizes is noted honestly.

## Avoid
- Changing the image, headline, audience, and landing page all in the same test.
- Calling a winner after 24 hours and 15 clicks.
- Promising guaranteed conversion lifts.
