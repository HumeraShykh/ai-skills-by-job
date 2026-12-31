---
name: follow-up-email-drafter
description: "Writes a polite, useful follow-up email after a proposal, quote, meeting or quiet thread, adding value or making the next step easier without nagging, with timing guidance and a final check-in option. Use when a prospect or client has not replied for several days or after sending a quote or proposal."
license: MIT
metadata:
  version: "1.0.0"
---

# Follow-Up Email Drafter

## When to use
- A prospect has not replied after receiving a proposal or quote.
- A conversation went quiet after a meeting.
- You want to follow up without sounding impatient.

## Inputs to ask for
1. What was sent or discussed, and when.
2. Relationship and previous communication.
3. Any useful update, resource or option to share.
4. Desired next step.

## Steps
1. Review what was last sent and any open questions.
2. Choose a reason to follow up beyond asking for a reply, such as answering a likely question or offering a short call.
3. Write a short, friendly opening that refers to the previous message.
4. Add value or make replying easy, such as offering to adjust the proposal.
5. Include one clear, low-pressure next step.
6. Keep the email brief.
7. Suggest timing for follow-ups and a final check-in that closes the loop politely.

## Output format
Return a Markdown follow-up with:
- `### Follow-Up Email` (subject line and body)
- `### Final Check-In` (subject line and body)
- `### Timing Notes` (bullets)
Target length: 180 to 380 words.

## Quality checklist
- [ ] The follow-up gives a reason to reply.
- [ ] The tone is polite and not guilt-inducing.
- [ ] There is one clear next step.
- [ ] A polite final check-in is included.

## Avoid
- Sending repeated follow-ups in a short period.
- Using guilt or pressure.
- Writing long recaps of the proposal.
- Pretending to reply to an earlier message that was not sent.
- Missing details (follow up email drafter): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Cold Outreach Email Writer](../cold-outreach-email-writer/SKILL.md) (for a first message to a new prospect); [Sales Call Recap Writer](../sales-call-recap-writer/SKILL.md) (to recap a call that just happened).
