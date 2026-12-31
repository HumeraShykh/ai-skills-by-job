---
name: color-palette-pairer
description: "Builds a website color system with hex codes, usage roles, contrast ratios and rules for hover, focus and status states. Use when choosing colors for a new site or rebrand, or when buttons, links or text are hard to read."
license: MIT
metadata:
  version: "1.0.0"
---

# Color Palette Pairer

## When to use
- A new site or rebrand needs a small, consistent color set.
- Buttons, links or text may be hard to read.
- A page uses too many colors and needs simplifying.

## Inputs to ask for
1. The business type and the feeling the site should give.
2. Existing brand or logo colors to keep.
3. Key elements: backgrounds, text, buttons, links, alerts.
4. Colors to avoid, such as competitors' colors.

## Steps
1. Keep an existing brand color as the primary; otherwise propose one that fits the requested feeling.
2. Assign roles before shades: background, surface, text, action, accent, border and status.
3. Limit the palette to one primary, one accent and four to six neutrals unless the brand defines more.
4. Check contrast for each text pair: 4.5:1 body text, 3:1 large text, icons and button borders.
5. If a brand color fails as text, keep it for fills and make a darker or lighter text variant.
6. Pair status colors with an icon or label so color is never the only signal.
7. Define hover, focus and disabled button states, with focus at least 3:1 against adjacent colors.
8. Show the palette with one sample button, link and alert.

## Output format
Return a Markdown color system with:
- `### Palette Direction` (2 sentences)
- `### Color Roles` table: `Role | Color Name | Hex | Where to Use It`
- `### Contrast Checks` table: `Text or Element | Foreground | Background | Ratio | Result`
- `### State and Status Rules` (button states and status colors)
- `### Sample Usage` (one button, one link, one alert)
Target length: 250 to 430 words.

## Quality checklist
- [ ] Every color has one clear role and a hex code.
- [ ] Contrast ratios are calculated, not guessed.
- [ ] Brand colors that fail as text stay for fills with a readable variant.
- [ ] Status colors are paired with icons or labels.

## Avoid
- Calling colors accessible without checking contrast.
- Using a light brand color for small text on a light background.
- Adding a new color for every section instead of reusing roles.
- Choosing status colors that look alike for color-blind visitors.
- Missing details (color palette pairer): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
