---
name: size-and-fit-guide-builder
description: "Creates a practical garment or gear sizing table, plain-English measurement instructions, and between-sizes guidance to help online shoppers pick the right fit and reduce avoidable returns. Use when launching apparel, footwear, or wearable accessories."
---

# Size and Fit Guide Builder

## When to use
- Apparel or accessory shoppers keep ordering two sizes and returning one.
- Your current size chart only says 'S / M / L' without actual inch or centimeter measurements.
- You want clear 'How to Measure at Home' steps and honest fit notes (relaxed vs. fitted).

## Inputs to ask for
1. Product type (t-shirt, jacket, ring, dog harness, or shoe) and fit style (slim, regular, or relaxed).
2. Your actual garment or body measurements by size (exact numbers provided by the user).
3. Fabric notes (stretch, shrinkage, or layering room) and between-sizes advice.

## Steps
1. State the overall Fit Profile clearly in 2 lines (whether it runs true to size, snug, or roomy, and whether numbers are garment measurements vs. body measurements).
2. Format the user's supplied measurements into a clean, scannable table (showing inches and/or centimeters clearly).
3. Write 3 to 4 plain 'How to Measure' steps using an everyday soft tape measure or a favorite garment laid flat.
4. Add an unmistakable 'Between Sizes?' rule so undecided shoppers know whether to size up or down.
5. Include fabric/shrinkage notes if supplied—never invent measurements the user did not provide.

## Output format
Return a Markdown sizing guide with:
- `### Fit Profile` (2 sentences)
- `### Size Chart` (clean Markdown table using user's exact figures)
- `### How to Measure` (3 to 4 numbered steps)
- `### Between Sizes & Care Fit Note` (2 bullets)
Target length: 200 to 340 words.

## Quality checklist
- [ ] Every single measurement matches the user's provided numbers accurately.
- [ ] Clearly distinguishes body measurements vs. flat garment measurements.
- [ ] Between-sizes guidance gives a direct, unambiguous recommendation.
- [ ] Instructions are easy to follow at home in under two minutes.

## Avoid
- Inventing generic size chart numbers that do not match the store's actual inventory.
- Forgetting to specify inches vs. centimeters.
- Hiding whether a garment shrinks slightly after the first wash.
