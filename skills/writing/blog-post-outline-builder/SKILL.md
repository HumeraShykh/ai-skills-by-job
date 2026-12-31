---
name: blog-post-outline-builder
description: "Creates a reader-focused outline for an educational or practical blog post, with a reader promise, working titles, ordered sections, key points, examples and word targets. Use when planning an article so the first draft follows a clear logic, or when a draft rambles and needs restructuring."
license: MIT
metadata:
  version: "1.0.0"
---

# Blog Post Outline Builder

## When to use
- You have a topic idea but no clear article structure.
- A draft wanders, repeats points or buries the answer readers came for.
- A writer or freelancer needs a brief defining sections before drafting.

## Inputs to ask for
1. The topic and the main question the reader wants answered.
2. The reader: who they are and what they already know.
3. Target length and the goal of the post, such as teaching, comparing or guiding a decision.
4. Key points, sources or examples that must be included.

## Steps
1. Write the reader promise: what the reader will know or be able to do afterwards.
2. Match depth to the reader: beginners need definitions early; experienced readers want specifics sooner.
3. Choose a structure: steps for how-to posts, criteria for comparisons, causes for explainers.
4. Draft three clear working titles without exaggeration.
5. Plan an opening of three or four lines naming the problem and what the post covers.
6. Build four to seven H2 sections in reader order, each with key points and an example idea.
7. Give each section a word target so the draft stays balanced.
8. Plan a close with a short recap and one natural next step.

## Output format
Return a Markdown outline with:
- `### Reader Promise` (1 sentence)
- `### Working Titles` (3 bullets)
- `### Opening` (3 to 4 lines)
- `### Section Outline` (H2 headings with key points, example idea and word target)
- `### Closing and Next Step` (2 sentences)
Target length: 250 to 420 words.

## Quality checklist
- [ ] The reader promise matches the main question.
- [ ] Sections follow the order the reader needs information.
- [ ] Each section has concrete points and an example idea.
- [ ] Word targets add up to roughly the target length.
- [ ] Titles are clear and free of hype.

## Avoid
- Using a generic introduction, body, conclusion structure throughout.
- Adding sections that repeat the same point in different words.
- Promising results the article cannot support.
- Writing the full draft when an outline was requested.
- Missing details (blog post outline builder): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
