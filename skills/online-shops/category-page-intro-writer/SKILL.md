---
name: category-page-intro-writer
description: "Writes concise, helpful intro copy and optional buying guidance for online store category and collection pages, explaining the range, helping shoppers choose and keeping products visible. Use when launching or improving a collection page so shoppers quickly understand what is available."
license: MIT
metadata:
  version: "1.0.0"
---

# Category Page Intro Writer

## When to use
- A new collection or category page needs a short introduction.
- Category pages have no copy or long text that pushes products down.
- Shoppers need help choosing between similar products in a category.

## Inputs to ask for
1. Category name and products included.
2. Who buys from this category and what they look for.
3. Key differences between products.
4. Tone and length preferences.

## Steps
1. Identify what shoppers want to know when they land on the category.
2. Write a short intro of two to four sentences describing the range, leading with the practical benefit to shoppers and grounding it in supplied facts.
3. Mention key differences, such as materials, sizes or uses.
4. Add optional buying guidance below the product grid if helpful.
5. Use natural keywords without stuffing.
6. Keep the intro short so products remain visible.
7. Avoid unsupported claims.

## Output format
Return a Markdown copy set with:
- `### Category Intro`
- `### Buying Guidance` (optional, below the grid)
- `### Notes` (bullets)
Target length: 150 to 380 words.

## Quality checklist
- [ ] The intro describes the range clearly.
- [ ] The intro is short enough to keep products visible.
- [ ] Buying guidance helps shoppers choose.
- [ ] Keywords are used naturally.

## Avoid
- Writing long introductions above the product grid.
- Stuffing keywords.
- Making unsupported claims.
- Repeating product descriptions.
- Missing details (category page intro writer): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Product Description Writer](../product-description-writer/SKILL.md) (for individual product pages).
