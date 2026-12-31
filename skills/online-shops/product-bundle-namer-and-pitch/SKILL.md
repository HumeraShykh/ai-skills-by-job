---
name: product-bundle-namer-and-pitch
description: "Creates clear bundle names, a short pitch, contents list and transparent value explanation for product kits, sets and gift boxes, using real prices and contents. Use when grouping complementary products into bundles or seasonal gift sets for an online shop."
license: MIT
metadata:
  version: "1.0.0"
---

# Product Bundle Namer and Pitch

## When to use
- You want to group complementary products into a bundle.
- A gift set needs a clear name and description.
- Existing bundle names are confusing or unclear about contents.

## Inputs to ask for
1. Products included and their individual prices.
2. Bundle price, if set.
3. Target customer or occasion.
4. Tone.

## Steps
1. Identify why the products belong together.
2. Suggest three bundle names that are clear and fit the tone.
3. Write a short benefit-led pitch explaining who the bundle is for and why it is useful, grounded only in supplied facts.
4. List contents clearly.
5. Explain value transparently using real prices, such as individual prices compared with bundle price.
6. Avoid exaggerating savings.
7. Add gift or occasion notes if relevant.

## Output format
Return a Markdown bundle kit with:
- `### Bundle Name Options` (3 bullets)
- `### Bundle Pitch`
- `### What Is Inside` (bullets)
- `### Value Explanation`
Target length: 150 to 380 words.

## Quality checklist
- [ ] Names are clear and fit the tone.
- [ ] Contents are listed accurately.
- [ ] Value explanation uses real prices.
- [ ] Savings are not exaggerated.

## Avoid
- Inventing savings or prices.
- Using vague names that hide contents.
- Making unsupported claims.
- Creating bundles of unrelated products.
- Missing details (product bundle namer and pitch): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
