---
name: contractor-handoff-checklist
description: "Builds a clear delegation brief for handing a defined project or recurring task to a freelancer, virtual assistant or contractor, covering context, deliverables, access, deadlines, quality standards, communication and review steps. Use when delegating work so the contractor has full context and fewer back-and-forth questions."
license: MIT
metadata:
  version: "1.0.0"
---

# Contractor Handoff Checklist

## When to use
- You are handing a task or project to a freelancer or assistant.
- Delegated work often comes back needing corrections because instructions were unclear.
- A recurring task needs a repeatable handoff.

## Inputs to ask for
1. The task or project and why it matters.
2. Deliverables, format and deadline.
3. Access, files and tools needed.
4. Quality standards and review process.

## Steps
1. Describe the task and its purpose.
2. Define deliverables, format and deadline.
3. List files, access and tools, sharing access securely rather than sending passwords in plain text.
4. Explain quality standards with examples of good work.
5. Set communication expectations: check-ins, questions and updates.
6. Define review steps and who approves.
7. Note constraints, such as brand rules or confidentiality.
8. Add a checklist for the contractor to confirm before starting.

## Output format
Return a Markdown brief with:
- `### Task Overview`
- `### Deliverables and Deadline` table: `Deliverable | Format | Deadline`
- `### Access and Materials`
- `### Quality Standards`
- `### Communication and Review`
- `### Contractor Confirmation` (checklist)
Target length: 220 to 420 words.

## Quality checklist
- [ ] Deliverables, format and deadline are clear.
- [ ] Access is shared securely.
- [ ] Quality standards include examples.
- [ ] Review and approval steps are defined.

## Avoid
- Sending passwords in plain text.
- Assuming the contractor knows unstated preferences.
- Leaving review steps undefined.
- Overloading the brief with unrelated background.
- Missing details (contractor handoff checklist): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
