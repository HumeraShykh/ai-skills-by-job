---
name: mobile-layout-reviewer
description: "Identifies mobile usability issues in a described webpage layout and recommends practical fixes for small screens. Use when adapting a desktop website design for phones or troubleshooting high mobile bounce rates."
---

# Mobile Layout Reviewer

## When to use
- You designed a site on a laptop and want to check what will break on a phone screen.
- Mobile visitors struggle to tap buttons, read tables, or fill out forms.
- You are handing off layout feedback to a web designer or WordPress builder.

## Inputs to ask for
1. A description of the page sections from top to bottom (or pasted HTML/CSS).
2. The primary action mobile visitors need to complete.
3. Any known elements like multi-column tables, popups, sticky bars, or large hero images.

## Steps
1. Walk through the layout assuming a 375px-wide phone screen.
2. Check above-the-fold clarity: confirm the main headline and primary button appear without heavy scrolling.
3. Spot horizontal overflow risks such as wide tables, multi-column cards, or fixed-width elements.
4. Check tap targets, spacing between links, and sticky banners that block reading space.
5. Evaluate form fields, font sizes, and image heights on small screens.
6. Prioritize fixes from highest impact (blocking actions) to nice-to-have polish.

## Output format
Return a Markdown review with:
- `### Top 3 Mobile Risks` (bulleted list)
- `### Section-by-Section Fixes` table with columns: `Area | Problem on Small Screens | Practical Fix`
- `### Quick Phone Test Checklist` (3 short checks the user can run on their own phone)
Target length: 200 to 360 words.

## Quality checklist
- [ ] Fixes are concrete enough for a non-developer or builder tool.
- [ ] Tap target sizing (at least 44x44px) and readable text (16px+ body) are addressed where relevant.
- [ ] Every mentioned layout element from the user's input is reviewed.
- [ ] Advice avoids unnecessary redesigns.

## Avoid
- Recommending complex custom code when a simple layout stack solves the issue.
- Ignoring popups or chat widgets that cover the main CTA on mobile.
- Giving vague feedback like 'make it responsive' without saying how.
