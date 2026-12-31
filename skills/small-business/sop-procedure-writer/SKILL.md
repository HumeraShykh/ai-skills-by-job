---
name: sop-procedure-writer
description: "Turns a repeatable business routine into a clean Standard Operating Procedure (SOP) with owner, trigger, tools, numbered steps, and quality checks. Use when documenting recurring tasks so staff or contractors can run them consistently."
---

# SOP Procedure Writer

## When to use
- Only one person knows how to run a weekly task and you want it written down clearly.
- New hires or contractors keep missing small steps in a routine workflow.
- You have voice notes or rough bullets of a process and need a tidy one-page SOP.

## Inputs to ask for
1. Task name, how often it happens (trigger), and who owns it.
2. Tools, logins, or templates required to complete it.
3. Rough bullet points of every step from start to finish.
4. How you verify the job was done properly and what to do if something goes wrong.

## Steps
1. Create a compact SOP header block (Title, Owner, Frequency/Trigger, Estimated Time, Last Updated).
2. List all required tools, folders, or templates upfront so nobody hunts mid-task.
3. Write 6 to 10 concrete, numbered steps with one action per step and clear decision rules.
4. Add a 3-item 'Definition of Done' check at the end so the operator can self-verify.
5. Include a short 'If Something Looks Off' escalation rule naming who to message.
6. Keep language plain so a brand-new hire could follow it on day one.

## Output format
Return a Markdown SOP document with:
- `### SOP Metadata` (5-row mini table: Owner, Trigger, Time, Tools, Review Cadence)
- `### Step-by-Step Procedure` (numbered steps)
- `### Definition of Done` (3 checkboxes)
- `### Escalation Rule` (1 to 2 sentences)
Target length: 220 to 380 words.

## Quality checklist
- [ ] Every step starts with a direct action verb.
- [ ] Prerequisites and tool links/paths appear before step 1.
- [ ] Definition of Done provides objective verification.
- [ ] No passwords or private secrets are placed inside the SOP.

## Avoid
- Writing long essay paragraphs instead of numbered instructions.
- Leaving out who to contact when an exception happens.
- Storing plain-text passwords inside shared SOP files.
