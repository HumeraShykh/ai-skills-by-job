---
name: cold-outreach-email-writer
description: "Drafts a short, respectful first-touch B2B outreach email built on one relevant, verifiable observation about the recipient, with a clear reason for writing and a low-pressure question, plus a subject line and follow-up option. Use when contacting a researched prospect or potential partner individually, not for bulk sending."
license: MIT
metadata:
  version: "1.0.0"
---

# Cold Outreach Email Writer

## When to use
- You want to contact a specific prospect or partner you have researched.
- Previous outreach emails were generic or too long.
- You need a short email that is easy to reply to.

## Inputs to ask for
1. Recipient's role and company.
2. Relevant observation about them, with source.
3. Your offer and why it may be relevant.
4. Desired next step.

## Steps
1. Confirm there is a genuine reason to contact this person.
2. Choose one relevant observation about the recipient or company.
3. Write a subject line that is short and honest.
4. Open with the observation, showing the email is written for them.
5. Explain briefly why you are writing and how your offer relates.
6. End with one low-pressure question or next step.
7. Keep the email under about 120 words.
8. Offer a short follow-up version if useful.

## Output format
Return a Markdown email with:
- `### Subject Line Options` (2 to 3 bullets)
- `### Email Draft`
- `### Short Follow-Up`
- `### Personalisation Notes` (bullets)
Target length: 180 to 380 words.

## Quality checklist
- [ ] The email uses a real, relevant observation.
- [ ] The email is short and easy to reply to.
- [ ] There is one clear question or next step.
- [ ] The tone is respectful and not pushy.

## Avoid
- Writing generic emails for bulk sending.
- Using misleading subject lines.
- Making exaggerated claims.
- Adding false familiarity or fake replies.
- Missing details (cold outreach email writer): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Follow-Up Email Drafter](../follow-up-email-drafter/SKILL.md) (after the first email gets no reply); [Networking Coffee Chat Note](../../cvs-and-jobs/networking-coffee-chat-note/SKILL.md) (for networking or informational chat requests).
