---
name: abandoned-cart-email-series
description: "Writes a respectful 2-email abandoned-cart reminder sequence that helps shoppers pick up where they left off without fake scarcity or pushy guilt trips. Use when setting up automated cart recovery flows in Shopify, WooCommerce, or Klaviyo."
---

# Abandoned Cart Email Series

## When to use
- Shoppers add items to cart and get distracted, and you want a helpful automated reminder.
- Your current cart emails sound pushy with fake countdown timers ('ACT NOW OR LOSE IT!').
- You want clean, trust-building copy that answers common checkout doubts like shipping or returns.

## Inputs to ask for
1. Store name and what you sell.
2. Key checkout reassurances (shipping speed/cost, return policy, or customer support email).
3. Whether Email 2 includes a modest honest incentive (such as free shipping or 10% off—optional; no fake offers).

## Steps
1. Write Email 1 (sent 2 to 4 hours after abandonment): light, helpful reminder noting their cart is saved, with a single clear button back to cart and a quick offer to answer questions.
2. Write Email 2 (sent 24 to 36 hours later): calmly address top checkout hesitations (shipping, returns, sizing/fit) and include the user's optional real incentive if provided.
3. Keep both emails short (60 to 100 words), clean, and mobile-friendly.
4. Provide 2 honest subject line options per email.
5. Explicitly exclude fake scarcity ('Only 1 left!' when stock is plentiful) or guilt phrasing ('Your cart is crying!').

## Output format
Return a Markdown email sequence with:
- `### Email 1: Helpful Reminder (2–4 Hours Later)` (2 subject options + body + CTA button)
- `### Email 2: Reassurance & Final Nudge (24–36 Hours Later)` (2 subject options + body + CTA button)
- `### Automation Guardrail` (1 to 2 sentences)
Target length: 200 to 340 words.

## Quality checklist
- [ ] Both emails stay respectful, helpful, and under 100 words.
- [ ] Only real policies or discounts supplied by the user appear.
- [ ] Clear link to return to cart and easy way to ask a support question are included.
- [ ] Zero fake urgency or manipulative guilt appears.

## Avoid
- Sending 5 cart emails in 48 hours.
- Claiming stock is 'almost gone' if your automation does not check real inventory.
- Training every shopper to abandon carts just to get a steep discount.
