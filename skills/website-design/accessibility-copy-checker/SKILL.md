---
name: accessibility-copy-checker
description: "Reviews webpage text, headings, link labels, form labels and image alt text for screen-reader clarity, with a rewrite for each problem. Use when a page draft or client homepage needs an accessibility copy review before publishing."
license: MIT
metadata:
  version: "1.0.0"
---

# Accessibility Copy Checker

## When to use
- A page draft is finished and you want to catch vague links, missing labels or skipped headings.
- A client asks for an accessibility review a developer can act on.
- A redesign changed images, buttons or forms, but alt text and labels were not updated.

## Inputs to ask for
1. The page text, HTML snippet or layout description.
2. Each image, what it shows and its current alt text.
3. The page's main purpose and audience.
4. Constraints, such as a CMS locking heading levels.

## Steps
1. Map the heading outline. Flag a missing or repeated H1; if a level is skipped, give the correct level.
2. Check every link and button label read on its own. Rewrite 'Click here' so the label names the destination or action.
3. If repeated labels lead to different places, give each a distinct label.
4. Sort images into informative (describe content), functional (describe the action) and decorative (empty alt).
5. Check form fields for visible labels, required markers and error messages that explain the fix.
6. Find meaning carried by color, position or an icon alone, and add text.
7. Expand acronyms on first use and split paragraphs over about five lines.
8. Rank findings: task-blocking issues come before polish.

## Output format
Return a Markdown report with:
- `### Summary` (2 to 3 sentences)
- `### Heading Outline` (current and corrected, or "No heading issues found")
- `### Issues and Rewrites` table: `Element | Current Copy | Issue | Suggested Rewrite | Impact` (High, Medium, Low)
- `### Image Alt Text` table: `Image | Type | Recommended Alt Text`
Target length: 250 to 420 words.

## Quality checklist
- [ ] Vague link or button labels have replacements that make sense alone.
- [ ] Alt text matches the image type; decorative images get empty alt.
- [ ] Heading problems name the correct level.
- [ ] Task-blocking issues are listed first.
- [ ] No claim of legal accessibility compliance is made.

## Avoid
- Adding keywords to alt text instead of describing the image or its action.
- Rewriting the author's voice when a small label fix is enough.
- Reporting issues without a paste-ready replacement.
- Giving decorative icons long descriptions.
- Missing details (accessibility copy checker): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
