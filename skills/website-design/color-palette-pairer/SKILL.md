---
name: color-palette-pairer
description: "Creates a cohesive website color system with hex codes, usage roles, and readability contrast notes. Use when picking brand colors for a new site or fixing clashing backgrounds and button colors."
---

# Color Palette Pairer

## When to use
- You are setting up a website template and do not know which colors go where.
- Your current site has too many bright colors competing for attention.
- You have one logo color and need matching neutral and accent shades.

## Inputs to ask for
1. Business type and personality (for example: calm, warm, modern, playful, or minimal).
2. Any existing brand or logo hex color you must keep (optional).
3. Preference for a light or dark background.

## Steps
1. Select a 5-color system: page background, subtle surface, primary text, brand primary, and accent/CTA.
2. Ensure the primary text and button label colors maintain strong visual contrast (aiming for 4.5:1 or higher for normal text).
3. Assign an exact usage ratio (roughly 60% neutral background, 30% secondary/text, 10% brand/CTA).
4. Provide exact hex codes and plain-English descriptions for each swatch.
5. Specify safe hover and border shades derived from the main palette.
6. Explain one common misuse to avoid with this specific palette.

## Output format
Return a Markdown guide with:
- `### Palette Overview` (2 sentences)
- `### Color Roles` table with columns: `Role | Name | Hex Code | Where to Use | Text Color on Top`
- `### Balance Rule` (3 short bullets on applying the palette cleanly)
Target length: 180 to 320 words.

## Quality checklist
- [ ] Exactly 5 to 6 clearly assigned colors with valid 6-digit hex codes.
- [ ] Every background/text pairing is high contrast and easy to read.
- [ ] Any existing brand color provided by the user is respected.
- [ ] Usage roles clearly distinguish buttons from body text and backgrounds.

## Avoid
- Pairing light yellow, pastel green, or light gray text on a white background.
- Giving 10+ colors that overwhelm a simple website.
- Using pure neon colors for large background blocks.
