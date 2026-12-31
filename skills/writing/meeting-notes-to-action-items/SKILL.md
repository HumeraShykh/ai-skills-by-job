---
name: meeting-notes-to-action-items
description: "Extracts clear decisions, owners, deadlines, and open questions from rough meeting notes or transcripts. Use when sending a crisp recap right after a team or client call to send a crisp recap everyone agrees on."
---

# Meeting Notes to Action Items

## When to use
- You scribbled messy bullet notes during a 45-minute call and need a clean summary.
- Projects stall because nobody wrote down who owns the next step.
- You want to send a short recap email to a client or team within 10 minutes of hanging up.

## Inputs to ask for
1. The rough meeting notes or transcript excerpt.
2. Meeting title and date.
3. Names of attendees (if not obvious from the notes).

## Steps
1. Read the notes and separate confirmed decisions from casual discussion.
2. Extract every concrete action item with a specific verb, owner name, and due date.
3. Mark missing owners or dates as 'Unassigned' or 'Needs date' so nothing slips silently.
4. List unresolved questions or parking-lot items separately.
5. Write a 2-sentence executive summary at the top for people who missed the call.
6. Keep the entire recap scannable in under 60 seconds.

## Output format
Return a Markdown recap with:
- `### Summary` (2 sentences)
- `### Decisions Made` (bulleted list)
- `### Action Items` table with columns: `Action | Owner | Due Date`
- `### Open Questions` (bulleted list)
Target length: 160 to 320 words.

## Quality checklist
- [ ] Every action item starts with a concrete verb.
- [ ] Missing owners or due dates are flagged clearly instead of guessed.
- [ ] Decisions are separated from unresolved questions.
- [ ] No details are fabricated beyond the source notes.

## Avoid
- Writing a chronological blow-by-blow transcript summary.
- Assigning deadlines or owners that were never mentioned in the notes.
- Burying action items inside dense paragraphs.
