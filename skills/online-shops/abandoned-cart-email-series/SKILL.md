---
name: abandoned-cart-email-series
description: "Writes a respectful two or three email abandoned cart reminder series that helps shoppers return to their cart, answers common hesitations and avoids fake scarcity, guilt or pressure. Use when setting up automated cart recovery emails in an online store platform or email tool."
license: MIT
metadata:
  version: "1.0.0"
---

# Abandoned Cart Email Series

## When to use
- Shoppers add items to their cart but leave without buying.
- A store has no cart reminder emails or uses pushy ones.
- You want reminders that answer common questions about shipping, returns or sizing.

## Inputs to ask for
1. Store type and products.
2. Common reasons shoppers hesitate, if known.
3. Shipping, returns and support details.
4. Timing preferences and any genuine offer.

## Steps
1. Plan two or three emails with timing, such as a few hours, one day and three days after abandonment.
2. Write the first email as a helpful reminder with a link back to the cart.
3. Use the second email to answer common hesitations, such as shipping costs, delivery times or returns.
4. Use the third email, if included, as a final polite reminder, including a genuine offer only if one exists.
5. Keep subject lines clear and honest.
6. Include support contact for questions.
7. Avoid fake countdown timers or invented scarcity.

## Output format
Return a Markdown series with:
- `### Series Overview` table: `Email | Timing | Purpose | Subject Line`
- `### Email Drafts` (each with subject line, preview text and body)
Target length: 250 to 480 words.

## Quality checklist
- [ ] Each email has a clear purpose.
- [ ] Subject lines are honest.
- [ ] Hesitations are answered with real store policies.
- [ ] No fake scarcity or pressure is used.

## Avoid
- Using fake urgency or countdown timers.
- Offering discounts that do not exist.
- Sending too many reminders.
- Guilt-tripping shoppers.
- Missing details (abandoned cart email series): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Post-Purchase Care Email](../post-purchase-care-email/SKILL.md) (for emails after the order); [Re-Engagement Email Writer](../../marketing/re-engagement-email-writer/SKILL.md) (for inactive subscribers or past customers).
