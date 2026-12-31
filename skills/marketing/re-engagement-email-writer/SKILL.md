---
name: re-engagement-email-writer
description: "Drafts a polite two-email check-in for inactive subscribers or past customers, offering a clear choice to stay, update preferences or leave, with subject lines and timing. Use when reconnecting with quiet contacts or cleaning a list while respecting consent and unsubscribes."
license: MIT
metadata:
  version: "1.0.0"
---

# Re-Engagement Email Writer

## When to use
- Subscribers have not opened or clicked emails for several months.
- Past customers have not returned and you want to check whether they are still interested.
- You want to clean an email list without surprising people.

## Inputs to ask for
1. Who the inactive contacts are and how long they have been inactive.
2. What they originally signed up for or bought.
3. Any useful updates, content or options you can offer.
4. Tone and sender name.

## Steps
1. Define inactivity using your own data, such as no opens or clicks in six months, noting that privacy features can affect open tracking.
2. Write a first email that reminds contacts what they signed up for and offers something useful.
3. Give clear choices: stay subscribed, update preferences, or unsubscribe.
4. Write a second email, sent about a week later, that calmly confirms what will happen if there is no response.
5. Keep subject lines honest and friendly, without guilt or false urgency.
6. Respect consent: only email contacts who opted in, and make unsubscribing easy.
7. Suggest how to handle non-responders, such as stopping regular sends.

## Output format
Return a Markdown sequence with:
- `### Audience and Timing` (2 sentences)
- `### Email 1` (subject line options, body)
- `### Email 2` (subject line options, body)
- `### After the Sequence` (bullets)
Target length: 220 to 420 words.

## Quality checklist
- [ ] Both emails offer clear choices, including unsubscribing.
- [ ] Subject lines are honest and free of guilt.
- [ ] The second email explains what happens next.
- [ ] Consent and easy unsubscribe are respected.

## Avoid
- Shaming contacts for not engaging.
- Emailing contacts who never opted in.
- Hiding the unsubscribe link.
- Using fake deadlines to force a response.
- Missing details (re engagement email writer): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Onboarding Email Sequence](../onboarding-email-sequence/SKILL.md) (for new sign-ups); [Abandoned Cart Email Series](../../online-shops/abandoned-cart-email-series/SKILL.md) (for shoppers who left items in a cart).
