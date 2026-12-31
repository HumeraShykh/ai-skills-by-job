---
name: post-purchase-care-email
description: "Drafts a warm post-purchase email, such as an order confirmation follow-up or delivery-day care guide, that helps customers use and care for their item, sets expectations and reduces avoidable support questions. Use when improving the experience after purchase for first-time buyers."
license: MIT
metadata:
  version: "1.0.0"
---

# Post-Purchase Care Email

## When to use
- Customers ask the same questions after receiving products.
- Products need care instructions to last well.
- You want a helpful follow-up after delivery.

## Inputs to ask for
1. Product and key care instructions.
2. Delivery and returns details.
3. Common post-purchase questions.
4. Tone and support contact.

## Steps
1. Choose the timing: after shipping, on delivery or a few days later.
2. Thank the customer and confirm what they ordered.
3. Share clear care or usage instructions.
4. Set expectations, such as how materials change over time.
5. Answer common questions briefly.
6. Include support contact and returns information.
7. Keep the email helpful rather than promotional.

## Output format
Return a Markdown email with:
- `### Subject Line and Preview Text`
- `### Email Body`
- `### Support and Returns`
Target length: 180 to 400 words.

## Quality checklist
- [ ] Care instructions are clear and accurate.
- [ ] Common questions are answered.
- [ ] Support and returns details are included.
- [ ] The tone is warm and helpful.

## Avoid
- Turning a care email into a sales pitch.
- Giving care advice that could damage the product.
- Leaving out support contact.
- Overloading the email with promotions.
- Missing details (post purchase care email): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Onboarding Email Sequence](../../marketing/onboarding-email-sequence/SKILL.md) (for a welcome sequence for new sign-ups).
