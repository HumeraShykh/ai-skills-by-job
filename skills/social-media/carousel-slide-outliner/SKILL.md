---
name: carousel-slide-outliner
description: "Breaks a practical topic into an 8-to-10-slide carousel for LinkedIn or Instagram with concise slide headlines, short body copy, and visual layout cues. Use when turning a guide, checklist, or comparison into swipeable slides."
---

# Carousel Slide Outliner

## When to use
- You want to design a clean educational carousel in Canva or Figma without overcrowding slides.
- You have a checklist or process and want one clear idea per slide.
- Your past slides had tiny walls of text that nobody swiped through on mobile.

## Inputs to ask for
1. Topic or checklist to turn into a carousel.
2. Platform (LinkedIn PDF or Instagram square/portrait).
3. Target audience and slide count (default: 8 to 10 slides).
4. Desired final-slide call to action.

## Steps
1. Design Slide 1 as a high-contrast cover with a clear 5-to-8-word headline and short subtitle.
2. Build Slide 2 to frame the problem or promise quickly so readers keep swiping.
3. Assign exactly one concrete point to each middle slide (max 25 to 35 words per slide for mobile legibility).
4. Include a simple visual cue for each slide (icon, mini table, before/after box, or numbered badge).
5. Create a clean recap slide near the end followed by a friendly final CTA slide.
6. Write a short accompanying post caption (2 to 4 lines).

## Output format
Return a Markdown slide deck plan with:
- `### Slide-by-Slide Copy` table with columns: `Slide | Headline | Body Copy (Max 35 Words) | Visual Cue`
- `### Accompanying Post Caption` (2 to 4 lines)
Target length: 220 to 380 words.

## Quality checklist
- [ ] Every slide stays under 35 words so typography stays large on phones.
- [ ] Each middle slide teaches one distinct, useful point.
- [ ] Slide 1 clearly states who it is for or what the reader learns.
- [ ] Final CTA matches the user's stated goal.

## Avoid
- Pasting 100-word paragraphs onto a single slide.
- Making Slide 1 vague ('Read this!') with no topic clarity.
- Repeating the same tip across multiple slides to pad slide count.
