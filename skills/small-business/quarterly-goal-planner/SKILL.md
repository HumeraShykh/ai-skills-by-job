---
name: quarterly-goal-planner
description: "Breaks a small business or solo founder's top two or three quarterly priorities into milestones, weekly habits, simple progress measures and review points, checking that the plan fits available time. Use when starting a new quarter to turn broad ambitions into a realistic 12-week plan."
license: MIT
metadata:
  version: "1.0.0"
---

# Quarterly Goal Planner

## When to use
- A new quarter is starting and goals need to become a practical plan.
- Too many priorities compete for limited time.
- Previous goals were not reviewed regularly.

## Inputs to ask for
1. Business context and current situation.
2. Goals or priorities for the quarter.
3. Time and resources available.
4. How progress can be measured.

## Steps
1. List possible priorities and choose the top two or three.
2. Make each priority specific and achievable within the quarter.
3. Break each priority into monthly milestones.
4. Define weekly habits or actions that support progress.
5. Choose simple progress measures based on available data.
6. Check the plan against available time and reduce scope if needed.
7. Schedule review points, such as every two weeks.
8. Note risks and dependencies.

## Output format
Return a Markdown plan with:
- `### Quarterly Priorities` (2 to 3 bullets)
- `### Milestones` table: `Priority | Month 1 | Month 2 | Month 3`
- `### Weekly Habits` (bullets)
- `### Progress Measures` (bullets)
- `### Review Points and Risks` (bullets)
Target length: 220 to 420 words.

## Quality checklist
- [ ] There are no more than three priorities.
- [ ] Milestones are realistic for the quarter.
- [ ] Progress measures use available data.
- [ ] Review points are scheduled.

## Avoid
- Setting too many priorities.
- Using vague goals that cannot be checked.
- Ignoring time and resource limits.
- Promising business results.
- Missing details (quarterly goal planner): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
