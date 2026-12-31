# Example: Color Palette Pairer

## Example input
Business: Fern & Flour, a neighbourhood bakery and cake-order studio launching its first website.
Feeling wanted: warm, fresh, homemade. Existing brand color: sage green #8FAF8A from the logo.
Pages: home, cake menu, order form, about. Avoid: bright red, which a nearby competitor uses.

## Example output
### Palette Direction
The palette keeps the logo's sage green as the brand color and surrounds it with warm cream and soft brown neutrals for a homemade feel. Because sage is too light for small text on cream, a deeper green handles text, links and buttons.

### Color Roles

| Role | Color Name | Hex | Where to Use It |
| :--- | :--- | :--- | :--- |
| Background | Warm cream | #FBF7F0 | Page background |
| Surface | Soft oat | #F1E9DC | Cards, menu sections, form panels |
| Primary text | Cocoa | #3B2F2A | Headings and body text |
| Secondary text | Walnut | #6B5B52 | Captions, helper text |
| Brand fill | Sage | #8FAF8A | Large shapes, header band, illustration accents |
| Primary action | Deep fern | #3F6B45 | Buttons, links, small icons |
| Border | Linen | #D9CDBB | Card edges, input borders |
| Error | Brick | #9A3B2E | Form errors, with an icon and message |

### Contrast Checks

| Text or Element | Foreground | Background | Ratio | Result |
| :--- | :--- | :--- | :--- | :--- |
| Body text | #3B2F2A | #FBF7F0 | 12.4:1 | Pass |
| Helper text | #6B5B52 | #F1E9DC | 5.3:1 | Pass |
| Button label (white) | #FFFFFF | #3F6B45 | 6.2:1 | Pass |
| Link text | #3F6B45 | #FBF7F0 | 5.9:1 | Pass |
| Sage as small text | #8FAF8A | #FBF7F0 | 2.2:1 | Needs darker variant |
| Error text | #9A3B2E | #FBF7F0 | 6.4:1 | Pass |

### State and Status Rules
- Hover: darken Deep fern buttons to #345A39; underline links on hover as well as changing color.
- Focus: 2 px outline in Cocoa #3B2F2A with a 2 px gap, visible on cream and oat.
- Disabled: Linen background #D9CDBB with Walnut text, plus the word "Unavailable" where relevant.
- Success: Deep fern with a check icon and the word "Sent".
- Warning: muted amber #8A5A00 with a warning icon and text label.
- Error: Brick #9A3B2E with an error icon and a message that says how to fix the field.

### Sample Usage
- Button: "Order a cake" in white #FFFFFF on Deep fern #3F6B45.
- Link: "See the cake menu" in Deep fern #3F6B45 on Warm cream #FBF7F0, underlined.
- Alert: "Please add a pickup date" in Brick #9A3B2E on Soft oat #F1E9DC, preceded by an error icon.
