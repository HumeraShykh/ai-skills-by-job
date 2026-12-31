# Example: Accessibility Copy Checker

## Example input
Review this draft snippet for a bakery site:
H1: Welcome
H3: Our Menu
Text: We bake fresh sourdough every morning. Click here to see our menu. Check the green button on the right to order. Our GF and DF options are listed below.
Images: 1) Photo of sliced sourdough loaf, current alt: 'bread1.jpg'. 2) Decorative wheat border divider, current alt: 'wheat border divider image'.

## Example output
### Summary
The draft is friendly and short, but four copy choices make it harder for screen-reader and keyboard users to navigate. Fixing the heading jump, vague links, color-only instruction, and image alt text will make the page much clearer.

### Issues & Rewrites

| Element | Current Copy | Issue | Suggested Rewrite |
| :--- | :--- | :--- | :--- |
| Heading level | `H1: Welcome` then `H3: Our Menu` | Skips `H2`, breaking outline navigation for screen readers; H1 is too generic. | `H1: Fresh Daily Sourdough Bakery` and `H2: Our Menu` |
| Link text | "Click here to see our menu." | "Click here" gives no context when read out of a link list. | "Browse our daily bread and pastry menu." |
| Direction cue | "Check the green button on the right to order." | Relies on color and screen position, which fails on mobile or for color-blind users. | "Select **Order Online** to place a pickup order." |
| Acronyms | "Our GF and DF options are listed below." | Unexplained abbreviations can confuse readers and screen readers. | "Our gluten-free (GF) and dairy-free (DF) options are listed below." |

### Alt Text Recommendations
- **Sliced sourdough loaf:** `alt="Crusty golden sourdough loaf sliced on a wooden cutting board"` (replaces the filename `bread1.jpg` with a plain description).
- **Decorative wheat border divider:** `alt=""` (marks the divider as decorative so screen readers skip it without announcing clutter).
