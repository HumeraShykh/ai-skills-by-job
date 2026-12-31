---
name: product-description-writer
description: "Writes clear, scannable online store product descriptions that combine practical benefits, accurate specifications, materials, sizing and care details, using only supplied product facts. Use when listing new products or improving descriptions that are vague, copied from suppliers or missing key details."
license: MIT
metadata:
  version: "1.0.0"
---

# Product Description Writer

## When to use
- New products need descriptions for an online store or marketplace.
- Existing descriptions are vague or copied from suppliers.
- Customers ask questions that the description should answer.

## Inputs to ask for
1. Product name, type and key features.
2. Materials, dimensions, sizes and care details.
3. Target customer and use.
4. Tone and platform.

## Steps
1. Identify the product's main use and customer.
2. Write a short opening that describes the product and its main benefit.
3. Write benefit-led highlights: start each key feature with the practical benefit, then the supplied feature that supports it.
4. List specifications clearly.
5. Include sizing and care details.
6. Use only supplied facts and flag missing details.
7. Keep formatting scannable.

## Output format
Return a Markdown description with:
- `### Product Title`
- `### Short Description` (2 to 3 sentences)
- `### Key Features` (benefit-led bullets: practical benefit, then the supplied feature)
- `### Specifications` table: `Detail | Information`
- `### Care`
- `### Missing Details` (bullets, or "None")
Target length: 180 to 420 words.

## Quality checklist
- [ ] Description uses supplied facts only.
- [ ] Benefits are linked to features.
- [ ] Specifications are complete or flagged.
- [ ] Formatting is easy to scan.

## Avoid
- Copying supplier descriptions.
- Inventing materials or features.
- Using hype words.
- Leaving out sizing or care details.
- Missing details (product description writer): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Category Page Intro Writer](../category-page-intro-writer/SKILL.md) (for category or collection pages); [Product Bundle Namer and Pitch](../product-bundle-namer-and-pitch/SKILL.md) (for kits and bundles).
