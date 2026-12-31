---
name: meeting-notes-to-action-items
description: "Extracts decisions, action items, owners, deadlines and open questions from rough meeting notes or transcripts, marking anything that was not agreed instead of guessing. Use when sending a recap after a team or client call so everyone agrees on what was decided and who does what next."
license: MIT
metadata:
  version: "1.0.0"
---

# Meeting Notes to Action Items

## When to use
- A meeting has ended and participants need a recap of decisions and next steps.
- Rough notes or a transcript mix discussion, decisions and tasks.
- Actions were mentioned without a clear owner or deadline and need flagging.

## Inputs to ask for
1. The meeting notes or transcript.
2. Meeting date, purpose and attendees.
3. Any known owners, deadlines or decisions confirmed after the meeting.
4. Preferred recap format or audience.

## Steps
1. Read the notes once to separate discussion from decisions, actions and questions.
2. Record a decision only when the notes show agreement; if the group leaned toward an idea without agreeing, list it as an open question.
3. Turn each commitment into an action starting with a verb, and keep one owner per action.
4. If an action has no owner, write Unassigned; if it has no deadline, write No date given. Do not invent either.
5. When the meeting date is known, convert relative dates such as Friday or next week into calendar dates. Flag a relative date only when the meeting date is missing or the wording is ambiguous.
6. List open questions separately, with who raised them if known.
7. Write a two-sentence summary of the meeting outcome.
8. End with items to confirm, so the sender can check gaps before sharing.

## Output format
Return a Markdown recap with:
- `### Summary` (2 sentences)
- `### Decisions Made` (bullets)
- `### Action Items` table: `Action | Owner | Due Date`
- `### Open Questions` (bullets)
- `### Items to Confirm` (bullets, or "None")
Target length: 180 to 380 words.

## Quality checklist
- [ ] Only agreed decisions are listed as decisions.
- [ ] Every action has an owner or is marked Unassigned.
- [ ] Missing deadlines are marked, not guessed.
- [ ] Relative dates are converted using the meeting date.
- [ ] Gaps are listed for confirmation before sending.

## Avoid
- Assigning tasks to people who did not agree to them.
- Turning suggestions into decisions.
- Leaving relative dates unconverted when the meeting date is known.
- Including long discussion details that hide the actions.
- Missing details (meeting notes to action items): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
