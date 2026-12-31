---
name: how-to-guide-writer
description: "Writes a clear step-by-step tutorial with prerequisites, numbered actions, expected results and troubleshooting tips, matched to the reader's skill level. Use when creating help-center articles, onboarding guides, training notes or customer walkthroughs."
license: MIT
metadata:
  version: "1.0.0"
---

# How-To Guide Writer

## When to use
- Customers or staff keep asking how to complete the same task.
- A new feature, tool or process needs a written walkthrough.
- An existing guide confuses readers because steps are missing or out of order.

## Inputs to ask for
1. The task and the result the reader should achieve.
2. The reader's skill level and the tool or system version.
3. The steps, screens or materials involved.
4. Common mistakes or questions from users.

## Steps
1. Define the finished result in one sentence so every step leads toward it.
2. List prerequisites: accounts, permissions, files or tools the reader needs before starting.
3. Break the task into single actions, one per step, in the order the reader performs them.
4. Start each step with a verb and name the exact button, menu or field.
5. Match detail to skill level: beginners need where to find things; experienced users need only the action.
6. Add expected results after key steps so readers can confirm they are on track.
7. Include troubleshooting for the common mistakes supplied, with the fix for each.
8. End with a short completion check and where to get help if the task fails.

## Output format
Return a Markdown guide with:
- `### Title`
- `### Before You Start` (prerequisites)
- `### Steps` (numbered, with expected results where useful)
- `### Troubleshooting` table: `Problem | Likely Cause | Fix`
- `### Completion Check` (1 to 3 bullets)
Target length: 250 to 450 words.

## Quality checklist
- [ ] The guide states the finished result.
- [ ] Prerequisites are listed before the steps.
- [ ] Each step contains one action and names exact controls.
- [ ] Troubleshooting covers the common mistakes supplied.
- [ ] The completion check confirms success.

## Avoid
- Combining several actions into one long step.
- Referring to buttons or menus that were not confirmed.
- Assuming knowledge the reader may not have.
- Skipping what the reader should see after important steps.
- Missing details (how to guide writer): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
