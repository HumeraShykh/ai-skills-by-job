---
name: mobile-layout-reviewer
description: "Reviews a webpage layout for small-screen problems such as cramped tap targets, hidden content, overflowing tables and heavy media, with fixes by priority. Use when adapting a desktop design for phones or when mobile visitors leave without acting."
license: MIT
metadata:
  version: "1.0.0"
---

# Mobile Layout Reviewer

## When to use
- A desktop layout is being adapted for phones and needs review.
- Mobile visitors leave quickly or rarely tap buttons.
- A client sends mobile screenshots and asks what to fix.

## Inputs to ask for
1. Mobile screenshots or a description of the phone-width layout.
2. The page's main action and most important content.
3. Known issues, such as complaints or analytics notes.
4. Platform constraints, such as a theme limiting layout changes.

## Steps
1. Check the first screen: the offer and main action should appear before banners, popups or large images.
2. Check tap targets: buttons and links should be about 44 by 44 px and spaced apart.
3. Find content hidden on mobile that desktop shows, and decide if it must stay reachable.
4. Find horizontal overflow: wide tables, fixed-width images, long text or widgets.
5. Check text: body around 16 px, comfortable line length, no text over busy images.
6. Review mobile forms: one column, labels above fields, correct keyboards, visible submit.
7. Flag heavy media, autoplay video or popups that cover content on first load.
8. Rank fixes by effect on the main action, separating theme settings from developer work.

## Output format
Return a Markdown review with:
- `### Mobile Summary` (2 to 3 sentences)
- `### Issues and Fixes` table: `Priority | Area | Problem | Recommended Fix` (Priority is High, Medium or Low)
- `### Quick Wins` (fixes possible in theme or page settings)
- `### Needs a Developer` (fixes needing code or template changes, or "None")
Target length: 220 to 400 words.

## Quality checklist
- [ ] The first screen is checked for the offer and main action.
- [ ] Tap target, overflow and text size issues are described specifically.
- [ ] Fixes are ranked by effect on the page's main action.
- [ ] Quick wins are separated from developer work.
- [ ] No metric is invented when analytics were not provided.

## Avoid
- Suggesting a separate mobile site when responsive fixes solve the problem.
- Hiding important content on mobile just to shorten the page.
- Recommending tiny text or tightly packed links to fit more on screen.
- Blaming mobile visitors instead of describing layout problems.
- Missing details (mobile layout reviewer): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
