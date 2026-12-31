---
name: meeting-agenda-builder
description: "Creates a time-boxed meeting agenda with a clear purpose, desired outcomes, pre-reads, topic owners, decision points and time for next steps. Use when preparing a team, client or project meeting so discussion stays focused and ends with clear actions."
license: MIT
metadata:
  version: "1.0.0"
---

# Meeting Agenda Builder

## When to use
- A meeting is scheduled and needs a clear agenda.
- Past meetings ran over time or ended without decisions.
- Attendees need to prepare before the meeting.

## Inputs to ask for
1. Meeting purpose and attendees.
2. Length and format.
3. Topics to cover and decisions needed.
4. Pre-reading or materials.

## Steps
1. Write the meeting purpose and desired outcomes.
2. Decide whether a meeting is needed or an update would be enough.
3. List topics and assign an owner to each.
4. Allocate time to each topic, leaving time for decisions and next steps.
5. Mark which topics need decisions.
6. List pre-reads and send them ahead of time.
7. Add a closing section for actions, owners and dates.

## Output format
Return a Markdown agenda with:
- `### Meeting Purpose and Outcomes`
- `### Pre-Reads`
- `### Agenda` table: `Time | Topic | Owner | Outcome Needed`
- `### Closing Actions` (prompts)
Target length: 180 to 400 words.

## Quality checklist
- [ ] The purpose and outcomes are clear.
- [ ] Each topic has an owner and time.
- [ ] Decision topics are marked.
- [ ] Time is left for next steps.

## Avoid
- Listing topics without outcomes.
- Overloading the agenda for the available time.
- Skipping pre-reads for decision topics.
- Ending without actions.
- Missing details (meeting agenda builder): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
