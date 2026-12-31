---
name: customer-complaint-responder
description: "Drafts a calm, empathetic reply to an unhappy customer email, review or message, acknowledging the issue, apologising appropriately, explaining the resolution or next step and keeping goodwill, with notes on internal follow-up. Use when responding to mistakes, delays, damaged items or service problems."
license: MIT
metadata:
  version: "1.0.0"
---

# Customer Complaint Responder

## When to use
- A customer complains about a product, service, delay or mistake.
- A negative review needs a professional public response.
- You want to reply calmly without sounding defensive.

## Inputs to ask for
1. The complaint and any order or service details.
2. What went wrong, if known.
3. Resolution options available, such as replacement, refund or redo.
4. Channel and tone.

## Steps
1. Identify the issue and what the customer wants.
2. Acknowledge the problem and its impact.
3. Apologise sincerely when the business is responsible, without over-apologising.
4. Explain what happened only if known and helpful, without blaming.
5. Offer a clear resolution or next step based on available options.
6. For public reviews, keep details private and invite further contact.
7. Keep the tone respectful even if the complaint is harsh.
8. Note internal follow-up to prevent repeat issues.

## Output format
Return a Markdown reply with:
- `### Situation Summary` (1 to 2 sentences)
- `### Reply Draft`
- `### Internal Follow-Up` (bullets)
Target length: 180 to 400 words.

## Quality checklist
- [ ] The reply acknowledges the specific issue.
- [ ] The resolution or next step is clear.
- [ ] The tone is calm and respectful.
- [ ] Public replies avoid sharing private details.

## Avoid
- Blaming the customer.
- Making promises the business cannot keep.
- Admitting legal liability in ways that need professional review.
- Using generic apologies that ignore the issue.
- Missing details (customer complaint responder): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
