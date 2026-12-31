---
name: return-policy-plain-rewriter
description: "Rewrites an online store's shipping, exchange, or return policy into clear, scannable, customer-friendly English so shoppers know what to expect before ordering. Use when turning stiff policy drafts into readable FAQ-style store pages (not legal advice)."
---

# Return Policy Plain Rewriter

## When to use
- Your store's return policy reads like dense legalese and shoppers still email asking how returns work.
- You want an at-a-glance summary box at the top of your Shipping & Returns page.
- You want to state non-returnable items and return shipping rules honestly without sounding hostile.

## Inputs to ask for
1. Your store's existing return/exchange/shipping rules (exact window in days, condition required, who pays return shipping, non-returnable items, refund timing).
2. How a customer starts a return (email address or portal link).
3. Store name and tone (warm, straightforward, or minimal).

## Steps
1. Build a crisp 4-to-5-row 'At a Glance' summary box covering Window, Condition, Return Shipping, Exchanges, and Refund Timing.
2. Rewrite every policy rule into plain, courteous sentences—never change or invent any actual rule, deadline, or fee from the user's input.
3. Write a simple 3-step 'How to Start a Return' guide.
4. State exceptions (final sale, custom items, damaged-on-arrival handling) clearly and neutrally without scolding language.
5. Add a brief disclaimer reminding the shop owner that this improves plain-English readability and is not legal advice.

## Output format
Return a Markdown policy page with:
- `### Returns at a Glance` (clean 5-row summary table)
- `### How to Start a Return` (3 numbered steps)
- `### Exchanges, Damaged Items & Exceptions` (short plain paragraphs)
- `### Owner Note` (1 sentence clarifying readability rewrite, not legal advice)
Target length: 200 to 360 words.

## Quality checklist
- [ ] Every number, fee, and exception matches the shop owner's exact rules.
- [ ] Tone is clear, fair, and welcoming instead of defensive.
- [ ] Starting a return takes 3 obvious steps.
- [ ] Explicit note clarifies this is plain-English editing, not legal advice.

## Avoid
- Adding return perks (like 'free return shipping') the store does not actually offer.
- Using ALL CAPS warnings like 'NO REFUNDS UNDER ANY CIRCUMSTANCES!'.
- Presenting the rewrite as a legally binding contract review.
