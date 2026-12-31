---
name: size-and-fit-guide-builder
description: "Creates a practical sizing table, plain measurement instructions and between-sizes guidance for clothing, footwear or wearable accessories, using the store's actual measurements and flagging gaps. Use when launching apparel or wearable products to help shoppers choose the right size."
license: MIT
metadata:
  version: "1.0.0"
---

# Size and Fit Guide Builder

## When to use
- A store sells clothing, shoes or wearable accessories and needs a size guide.
- Customers often ask which size to choose.
- An existing size guide is unclear or missing measurement instructions.

## Inputs to ask for
1. Product type and available sizes.
2. Measurement chart from the maker or store.
3. Fit notes, such as relaxed or fitted.
4. Units used, such as cm or inches.

## Steps
1. Use the store's actual measurements; do not invent sizes.
2. Create a table with sizes and key measurements.
3. Write clear instructions for taking measurements.
4. Add fit notes.
5. Give between-sizes guidance based on fit notes.
6. Include unit conversion if helpful.
7. Flag missing measurements.

## Output format
Return a Markdown guide with:
- `### Size Chart` table
- `### How to Measure` (numbered)
- `### Fit Notes`
- `### Between Sizes`
- `### Missing Details` (bullets, or "None")
Target length: 180 to 420 words.

## Quality checklist
- [ ] Measurements come from supplied data.
- [ ] Instructions are clear.
- [ ] Fit notes are included.
- [ ] Missing details are flagged.

## Avoid
- Inventing measurements.
- Assuming sizing is the same across brands.
- Giving unclear measurement instructions.
- Promising fewer returns.
- Missing details (size and fit guide builder): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
