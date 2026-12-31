---
name: accessibility-copy-checker
description: "Reviews webpage text, headings, link labels, and image alt text for screen-reader clarity and plain readability. Use when auditing a webpage draft before publishing to make content easier for everyone to read."
---

# Accessibility Copy Checker

## When to use
- You wrote webpage copy and want to catch vague links like 'Click here' before publishing.
- You need clean, descriptive alt text for product or team photos.
- A client asked for a quick accessibility copy review of their homepage.

## Inputs to ask for
1. The webpage text or HTML snippet to review.
2. Short descriptions of any images on the page and their current alt text.
3. The main audience for the page.

## Steps
1. Check heading order (H1, H2, H3) to verify there is one H1 and no skipped levels.
2. Flag non-descriptive link labels such as 'Click here', 'Read more', or raw URLs.
3. Review image alt text to ensure informative images describe purpose and decorative images stay empty.
4. Identify overly dense paragraphs, unexplained acronyms, or text relying only on color or position ('on the right').
5. Rewrite each flagged item with a concrete, copy-paste-ready replacement.
6. Summarize the top three improvements by impact.

## Output format
Return a Markdown report with:
- `### Summary` (2 to 3 sentences)
- `### Issues & Rewrites` table with columns: `Element | Current Copy | Issue | Suggested Rewrite`
- `### Alt Text Recommendations` (bulleted list)
Target length: 200 to 380 words.

## Quality checklist
- [ ] Every vague link label has a self-explanatory replacement.
- [ ] Heading hierarchy has no skipped levels.
- [ ] Alt text avoids starting with 'Image of' or 'Picture of'.
- [ ] No advice claims legal WCAG compliance certification.

## Avoid
- Stuffing keywords into image alt text instead of describing what is shown.
- Rewriting the author's tone completely when only small clarity fixes are needed.
- Leaving out why an issue matters to screen-reader or keyboard users.
