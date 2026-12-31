---
name: social-post-audit-checklist
description: "Reviews a draft social media post for opening clarity, readability, audience fit, accuracy, accessibility and call-to-action fit, then provides a tightened rewrite and a checklist of changes. Use when reviewing an important announcement, launch or educational post before publishing."
license: MIT
metadata:
  version: "1.0.0"
---

# Social Post Audit Checklist

## When to use
- An important post is ready and you want a final review.
- A draft feels unclear, too long or off-tone for the audience.
- You want to check accessibility details such as alt text and captions.

## Inputs to ask for
1. The draft post, including caption and any visual description.
2. Platform and audience.
3. Goal of the post.
4. Brand voice notes.

## Steps
1. Check the opening: does the first line make the topic clear?
2. Check readability: paragraph length, line breaks and clarity.
3. Check audience fit and tone.
4. Check accuracy of facts, dates, prices and links.
5. Check accessibility: alt text for images, captions for video, readable hashtags.
6. Check the call to action: one clear action that matches the goal.
7. Rewrite the post with improvements.
8. List changes and any facts to confirm.

## Output format
Return a Markdown audit with:
- `### Review Summary` (2 sentences)
- `### Checklist` table: `Check | Finding | Suggestion`
- `### Revised Post`
- `### Facts to Confirm` (dates, prices or links to verify)
Target length: 200 to 420 words.

## Quality checklist
- [ ] The opening is checked for clarity.
- [ ] Accessibility details are reviewed.
- [ ] The revised post keeps the original facts.
- [ ] Facts to confirm are listed.

## Avoid
- Rewriting in a voice that does not fit the brand.
- Adding claims or offers not in the draft.
- Ignoring alt text and captions.
- Adding too many hashtags.
- Missing details (social post audit checklist): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
