---
name: article-heading-optimizer
description: "Structures or reorganizes an article's H1, H2, and H3 heading hierarchy so readers can skim effortlessly and subtopics are covered thoroughly. Use when outlining a new SEO article or fixing a messy draft with vague headings."
---

# Article Heading Optimizer

## When to use
- Your draft article has generic headings like 'Overview' and 'Things to Consider' that tell skimmers nothing.
- You want to make sure your article answers every natural sub-question around a topic.
- Your H2 and H3 levels are tangled or out of logical sequence.

## Inputs to ask for
1. Primary topic or target search query.
2. Existing headings or rough draft (optional).
3. Target reader and article goal (how-to, guide, comparison, or explainer).

## Steps
1. Write one clear, specific H1 that matches the searcher's exact question.
2. Map 4 to 7 logical H2 sections in the order a reader needs them (basics -> steps/options -> edge cases -> FAQ).
3. Add concise H3 subheadings only where an H2 genuinely breaks into 2+ sub-parts.
4. Check that every heading uses natural language instead of forced keyword repetition.
5. Note 1 to 2 specific content gaps (questions real readers ask) that the new heading structure fills.
6. Verify clean nesting (H1 -> H2 -> H3, never jumping H1 -> H3).

## Output format
Return a Markdown outline with:
- `### Optimized Heading Tree` (indented list clearly labeled `H1`, `H2`, `H3` with a 1-line note per H2)
- `### What Improved` (3 short bullets)
Target length: 180 to 320 words.

## Quality checklist
- [ ] Exactly one H1 appears at the top.
- [ ] No heading levels are skipped.
- [ ] A reader skimming only the headings understands the full arc of the article.
- [ ] Keywords appear naturally without awkward repetition.

## Avoid
- Stuffing the exact target keyword into every single H2.
- Using cryptic clever headings that force readers to read the paragraph to understand the topic.
- Creating H3 headings for single two-sentence notes.
