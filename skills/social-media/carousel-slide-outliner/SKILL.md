---
name: carousel-slide-outliner
description: "Breaks a practical topic into a swipeable carousel of 6 to 10 slides for LinkedIn or Instagram, with a cover hook, one idea per slide, short copy, visual cues and a closing slide. Use when turning a guide, checklist, lesson or comparison into slides people can read quickly."
license: MIT
metadata:
  version: "1.0.0"
---

# Carousel Slide Outliner

## When to use
- A guide or checklist would work better as slides than as a long caption.
- A carousel draft has too much text on each slide or no clear flow.
- You want to reuse a blog post or talk as a visual summary.

## Inputs to ask for
1. The topic and source material.
2. Platform (LinkedIn or Instagram) and audience.
3. Goal of the carousel, such as saves, replies or link clicks.
4. Brand or design notes, if any.

## Steps
1. Choose one takeaway for the carousel.
2. Write a cover slide headline that states the benefit or problem clearly.
3. Break the content into one idea per slide, in a logical order.
4. Keep slide text short: a headline and one to three short lines.
5. Add visual cues, such as icons, numbered steps or simple diagrams.
6. Plan a closing slide with a recap and one call to action suited to the goal.
7. Write a caption that adds context and does not repeat every slide.
8. Check readability on a phone: large text, strong contrast.

## Output format
Return a Markdown outline with:
- `### Carousel Goal` (1 sentence)
- `### Slides` table: `Slide | Headline | Body Text | Visual Cue`
- `### Caption`
Target length: 220 to 420 words.

## Quality checklist
- [ ] The cover states a clear benefit or problem.
- [ ] Each slide has one idea.
- [ ] Slide text is short enough to read on a phone.
- [ ] The closing slide has one call to action.

## Avoid
- Putting paragraphs of text on slides.
- Using clickbait covers that the slides do not deliver.
- Adding several calls to action.
- Using low-contrast text.
- Missing details (carousel slide outliner): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [LinkedIn Story Post Writer](../linkedin-story-post-writer/SKILL.md) (for a single LinkedIn post).
