---
name: article-heading-optimizer
description: "Structures or reorganises an article's H1, H2 and H3 headings so readers can skim, each section covers one clear subtopic, and the heading order follows a logical hierarchy. Use when outlining a new article or fixing a draft with vague, repetitive or out-of-order headings."
license: MIT
metadata:
  version: "1.0.0"
---

# Article Heading Optimizer

## When to use
- A draft has vague headings such as Introduction or More Tips that do not tell readers what follows.
- You are outlining a new article and want headings that match what searchers want to know.
- Headings skip levels or repeat the same idea in different words.

## Inputs to ask for
1. The article draft or outline, with current headings.
2. The main search query or reader question.
3. Related questions readers ask, if known.
4. Any required sections, such as an FAQ or checklist.

## Steps
1. Identify the main question the article answers and check that the H1 states it clearly.
2. List the subtopics a reader needs, in the order they need them.
3. Check the heading hierarchy: one H1, H2 for main sections, H3 for subsections, with no skipped levels.
4. Rewrite vague headings so each describes its section's content in plain words.
5. Merge headings that cover the same subtopic and split sections that cover several.
6. Use question-style headings only where readers actually ask that question.
7. Include the main topic naturally where it fits, without repeating keywords in every heading.
8. Check that scanning only the headings gives a fair summary of the article.

## Output format
Return a Markdown plan with:
- `### Heading Review` (2 sentences)
- `### Proposed Headings` (outline with H1, H2 and H3)
- `### Changes` table: `Current Heading | Proposed Heading | Reason`
Target length: 200 to 400 words.

## Quality checklist
- [ ] There is one clear H1.
- [ ] Heading levels are not skipped.
- [ ] Each heading describes its section.
- [ ] The outline follows the reader's order of needs.

## Avoid
- Stuffing keywords into headings.
- Using clever headings that hide the content.
- Adding headings for sections with little content.
- Changing heading levels only for visual size.
- Missing details (article heading optimizer): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Title and Meta Writer](../title-and-meta-writer/SKILL.md) (for the title tag and meta description); [Blog Post Outline Builder](../../writing/blog-post-outline-builder/SKILL.md) (to plan a new article from scratch).
