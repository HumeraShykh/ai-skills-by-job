---
name: sales-call-recap-writer
description: "Turns rough sales or client call notes into a clear recap email confirming goals, priorities, decisions, open questions and next actions with owners and dates, marking anything unclear for confirmation. Use when sending a follow-up soon after a sales or consultation call to keep a shared understanding."
license: MIT
metadata:
  version: "1.0.0"
---

# Sales Call Recap Writer

## When to use
- A sales or consultation call has ended and the client should receive a recap.
- Call notes are rough and need organising into clear next steps.
- You want both sides to confirm the same understanding.

## Inputs to ask for
1. Call notes or transcript.
2. Attendees and date.
3. Agreed next steps and dates.
4. Tone and sender details.

## Steps
1. Identify the client's goals and priorities from the notes.
2. Separate agreed decisions from ideas discussed.
3. List next actions with owners and dates; mark missing details as to be confirmed.
4. List open questions.
5. Write a friendly recap email with clear sections.
6. Invite the client to correct anything that does not match their understanding.
7. Keep the email concise.

## Output format
Return a Markdown recap with:
- `### Recap Email` (subject line and body with sections for goals, decisions, next steps and open questions)
- `### Items to Confirm` (bullets, or "None")
Target length: 180 to 400 words.

## Quality checklist
- [ ] Goals and decisions reflect the notes.
- [ ] Next steps have owners and dates or are marked to confirm.
- [ ] Open questions are listed.
- [ ] The client is invited to correct the recap.

## Avoid
- Adding commitments not made on the call.
- Leaving next steps without owners.
- Writing long summaries of every topic.
- Guessing dates.
- Missing details (sales call recap writer): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Meeting Notes to Action Items](../../writing/meeting-notes-to-action-items/SKILL.md) (for internal meeting notes); [Follow-Up Email Drafter](../follow-up-email-drafter/SKILL.md) (for a later nudge on a quiet thread).
