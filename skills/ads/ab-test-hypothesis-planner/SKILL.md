---
name: ab-test-hypothesis-planner
description: "Designs a single-variable ad or landing page test with a clear hypothesis, control and variant, primary metric, minimum run time and decision rules set before launch. Use when planning split tests so results lead to clear lessons instead of reacting to early or noisy data."
license: MIT
metadata:
  version: "1.0.0"
---

# A/B Test Hypothesis Planner

## When to use
- You want to test a change to an ad, headline, image or landing page.
- Past tests were stopped early or changed several things at once.
- A team needs a written test plan before spending budget.

## Inputs to ask for
1. What you want to improve and why.
2. The element to test and the proposed change.
3. Current traffic or impressions and conversion data, if available.
4. Budget and time available.

## Steps
1. Write the hypothesis: if we change X, we expect Y to change, because Z.
2. Choose one variable to change between control and variant.
3. Choose one primary metric tied to the goal, and secondary metrics for context.
4. Estimate how much traffic is needed to detect a meaningful difference, using baseline rates if available.
5. Set a minimum run time covering full weekly cycles, usually at least one to two weeks.
6. Define decision rules before launch: what result leads to adopting, rejecting or extending the test.
7. List factors that could distort results, such as seasonality or overlapping campaigns.
8. Plan how results will be recorded.

## Output format
Return a Markdown test plan with:
- `### Hypothesis`
- `### Test Setup` table: `Element | Control | Variant`
- `### Metrics` (primary and secondary)
- `### Duration and Sample`
- `### Decision Rules` (bullets)
- `### Risks to Results` (bullets)
Target length: 200 to 420 words.

## Quality checklist
- [ ] The hypothesis includes a reason.
- [ ] Only one variable changes.
- [ ] The primary metric matches the goal.
- [ ] Decision rules are set before launch.

## Avoid
- Testing several changes at once.
- Stopping a test as soon as one variant leads.
- Choosing metrics after seeing results.
- Promising that a variant will win.
- Missing details (ab test hypothesis planner): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
