---
name: re-engagement-email-writer
description: "Drafts a polite 2-email check-in sequence for quiet email subscribers or past customers to confirm interest and keep your list clean. Use when trimming inactive contacts or reconnecting after a quiet stretch."
---

# Re-Engagement Email Writer

## When to use
- Part of your email list has not opened an email in 90+ days and you want to clean it respectfully.
- You paused sending updates for a few months and want to restart without awkwardness.
- You want to reconnect with past clients gently without sounding needy.

## Inputs to ask for
1. Who the recipients are (newsletter readers, past buyers, or dormant free users).
2. How long they have been quiet (or how long since you last emailed).
3. One genuinely helpful resource, update, or simple question to offer.
4. Whether inactive subscribers will be automatically unsubscribed if they do not click.

## Steps
1. Write Email 1 as a warm, zero-guilt check-in sharing one useful update or asking a simple preference question.
2. Write Email 2 (sent 5 to 7 days later to non-responders) as a clear, polite 'Should we stay in touch?' note with an easy one-click Stay or Unsubscribe choice.
3. Keep both emails short (50 to 100 words each) so they respect the reader's time.
4. Avoid guilt-trip subject lines ('Why did you leave us?') or fake urgency.
5. Include a brief list-hygiene note explaining what to do with non-openers afterward.

## Output format
Return a Markdown pack with:
- `### Email 1: Warm Check-In` (Subject + Body)
- `### Email 2: Simple Stay-or-Go Note (5–7 Days Later)` (Subject + Body)
- `### List Cleanup Note` (2 sentences)
Target length: 180 to 320 words.

## Quality checklist
- [ ] Tone is respectful with zero guilt-tripping.
- [ ] Unsubscribe or opt-out option is clear and frictionless.
- [ ] Email 1 leads with genuine value or helpful clarity.
- [ ] Both emails stay under 110 words.

## Avoid
- Using passive-aggressive lines like 'We noticed you have been ignoring us'.
- Tricking people into opening with 'Re:' or 'Urgent account notice'.
- Keeping non-responders on the list after promising to remove them.
