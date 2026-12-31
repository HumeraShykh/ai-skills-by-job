---
name: product-bundle-namer-and-pitch
description: "Creates clear bundle names, transparent value-breakdown copy, and 'What Is Inside' bullets for ecommerce product kits and gift sets. Use when grouping complementary items to raise average order value or launch seasonal gift boxes."
---

# Product Bundle Namer and Pitch

## When to use
- You want to group 2 to 4 complementary products into a starter kit or gift box.
- Shoppers ignore your current bundle because it is unclear what is inside or how much they save.
- You want 3 clear bundle name options and ready-to-paste product-page copy.

## Inputs to ask for
1. Exact list of items included in the bundle and their individual prices.
2. Bundle price (and exact dollar/percentage savings, if any).
3. Who the bundle is ideal for (beginner, gift buyer, or restock shopper).

## Steps
1. Calculate the exact standalone total and exact dollar/percentage savings accurately from the user's numbers.
2. Brainstorm 3 clear, descriptive bundle names (avoiding vague names that hide what is inside).
3. Write a crisp 2-sentence pitch explaining why these items work better together.
4. Create a clean 'What Is Included' table showing each item, size/spec, and individual value.
5. Add a short 'Who This Kit Is For' bullet block to help shoppers self-select confidently.

## Output format
Return a Markdown bundle kit with:
- `### 3 Bundle Name Options` (with 1-line rationale each)
- `### Bundle Pitch` (2 sentences)
- `### What Is Inside & Savings Breakdown` (table: `Item | Details | Individual Price` + Bundle Total row)
- `### Ideal For` (2 to 3 bullets)
Target length: 180 to 320 words.

## Quality checklist
- [ ] Arithmetic for standalone total and bundle savings is 100% accurate.
- [ ] Bundle names clearly signal what is inside or who it helps.
- [ ] Every included item and size matches the user's input.
- [ ] No fake inflated 'compare at' prices are invented.

## Avoid
- Inflating individual prices to invent a fake discount.
- Giving cute abstract names ('The Aura Collection') that leave buyers guessing what is in the box.
- Bundling random unrelated leftovers just to clear shelves.
