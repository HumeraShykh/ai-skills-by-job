---
name: sop-procedure-writer
description: "Turns a repeatable business routine into a clear standard operating procedure with purpose, owner, trigger, tools, numbered steps, quality checks and troubleshooting, written so a new team member can follow it. Use when documenting recurring tasks so staff or contractors can complete them consistently."
license: MIT
metadata:
  version: "1.0.0"
---

# SOP Procedure Writer

## When to use
- A recurring task depends on one person who knows how it works.
- New staff or contractors need instructions for routine work.
- A process is done differently each time and causes mistakes.

## Inputs to ask for
1. The task and its purpose.
2. Who performs it and what triggers it.
3. Steps, tools and access needed.
4. Common mistakes or quality checks.

## Steps
1. Define the purpose and scope of the procedure.
2. Identify the owner and trigger.
3. List tools, materials and access.
4. Write steps in order, one action per step, starting with a verb.
5. Add decision points where steps vary.
6. Add quality checks to confirm the task is done correctly.
7. Add troubleshooting for common problems.
8. Note review frequency.

## Output format
Return a Markdown SOP with:
- `### Purpose and Scope`
- `### Owner, Trigger and Tools`
- `### Procedure` (numbered steps)
- `### Quality Checks` (checklist)
- `### Troubleshooting` table: `Problem | Action`
- `### Review`
Target length: 220 to 450 words.

## Quality checklist
- [ ] Steps are in order and contain one action each.
- [ ] Owner and trigger are stated.
- [ ] Quality checks confirm completion.
- [ ] Troubleshooting covers common problems.

## Avoid
- Writing vague steps that assume prior knowledge.
- Combining several actions in one step.
- Leaving out decision points.
- Including passwords in the procedure.
- Missing details (sop procedure writer): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
