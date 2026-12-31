# Example: A/B Test Hypothesis Planner

## Example input
Context: Google search ads for an online bookkeeping service. Current ad headline focuses on "Affordable bookkeeping". Idea: test a headline focused on "Bookkeeping for small shops".
Goal: more sign-up form submissions. Data: about 1,500 ad clicks per month, about 4% submit the form. Time: 4 weeks.

## Example output
### Hypothesis
If the headline focuses on bookkeeping for small shops instead of affordability, the form submission rate will increase, because small shop owners may feel the service is meant for businesses like theirs.

### Test Setup

| Element | Control | Variant |
| :--- | :--- | :--- |
| Headline focus | Affordable bookkeeping | Bookkeeping for small shops |
| Other headlines, descriptions, landing page | Unchanged | Unchanged |

### Metrics
- Primary: form submission rate from ad clicks.
- Secondary: click-through rate and cost per submission.

### Duration and Sample
With about 1,500 clicks per month and a 4% submission rate, expect roughly 60 submissions per month across both versions. Run the test for four weeks so each version receives enough clicks and full weekly cycles are included. If submissions remain very low, extend the test rather than deciding early.

### Decision Rules
- Adopt the variant if it has a clearly higher submission rate after the full test period.
- Keep the control if the variant is lower or the difference is small.
- Extend the test if results are close or traffic was lower than expected.

### Risks to Results
- Month-end or tax deadline periods may change visitor behaviour.
- Changes to bids, budgets or the landing page during the test.
- Low submission numbers make small differences unreliable.
