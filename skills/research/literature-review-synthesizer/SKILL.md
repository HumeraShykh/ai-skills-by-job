---
name: literature-review-synthesizer
description: "Synthesises findings, agreements, disagreements and gaps across two to eight pasted articles, papers or summaries, organised by theme rather than source, with a source comparison table. Use when writing a student literature review, background brief or reading summary."
license: MIT
metadata:
  version: "1.0.0"
---

# Literature Review Synthesizer

## When to use
- You have read several sources and need to combine them by theme.
- A draft literature review summarises sources one by one instead of comparing them.
- You need to identify gaps or disagreements across readings.

## Inputs to ask for
1. The sources, pasted as text, abstracts or detailed notes, with citations.
2. The review question or topic.
3. Required citation style, if any.
4. Length or structure requirements.

## Steps
1. Record each source's citation, purpose, method and main findings.
2. Identify themes that appear across sources.
3. Organise the synthesis by theme, comparing what sources say within each theme.
4. Note agreements, disagreements and differences in methods or samples that may explain them.
5. Identify gaps: questions not addressed, limited samples or missing contexts.
6. Use only what the sources say; do not add findings.
7. Keep citations attached to each point.
8. Suggest how the gaps could guide further reading or research.

## Output format
Return a Markdown synthesis with:
- `### Source Overview` table: `Source | Focus | Method | Main Finding`
- `### Synthesis by Theme` (theme headings with comparisons and citations)
- `### Agreements and Disagreements` (bullets)
- `### Gaps` (bullets)
Target length: 250 to 500 words.

## Quality checklist
- [ ] The synthesis is organised by theme, not source by source.
- [ ] Each point has a citation.
- [ ] Disagreements and method differences are noted.
- [ ] Gaps are based on the sources provided.

## Avoid
- Summarising each source separately without comparison.
- Adding findings not present in the sources.
- Treating abstracts as full papers without noting it.
- Presenting one study's result as settled fact.
- Missing details (literature review synthesizer): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
