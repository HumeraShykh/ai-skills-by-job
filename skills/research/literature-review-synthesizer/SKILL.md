---
name: literature-review-synthesizer
description: "Synthesizes key findings, points of agreement, disagreements, and research gaps across 2 to 8 pasted articles, summaries, or papers. Use when writing a student literature review, background brief, or reading synthesis."
---

# Literature Review Synthesizer

## When to use
- You read 5 articles or studies for a class paper or work brief and need to connect them by theme.
- Your draft review just lists 'Author A said X, Author B said Y' without showing how they relate.
- You want to identify where sources agree, disagree, or leave open questions.

## Inputs to ask for
1. Your core research question or topic.
2. Summaries, abstracts, or key excerpts of 2 to 8 sources (with author/title/year).
3. Intended reader (university instructor, team lead, or general audience).

## Steps
1. Catalog each provided source briefly (Author/Year, method or scope, core finding) strictly from the supplied text.
2. Identify 2 to 3 major points where multiple sources agree.
3. Identify any contradictions, boundary conditions, or differing methods across sources.
4. Highlight 2 clear gaps or unanswered questions left by the current set of readings.
5. Write a cohesive 1-paragraph thematic synthesis draft the user can build on.
6. Never invent citations, page numbers, or findings not present in the provided sources.

## Output format
Return a Markdown synthesis with:
- `### Source Map` table with columns: `Source | Scope / Method | Core Finding`
- `### Where Sources Agree` (2 to 3 bullets)
- `### Tensions & Differences` (1 to 2 bullets)
- `### Research Gaps` (2 bullets)
- `### Sample Synthesis Paragraph` (80 to 120 words)
Target length: 240 to 420 words.

## Quality checklist
- [ ] Every claim maps accurately to a named source provided by the user.
- [ ] Synthesis groups ideas by theme rather than one-by-one summaries.
- [ ] Contradictions and limitations are explained clearly.
- [ ] No outside citations or unverified statistics are invented.

## Avoid
- Hallucinating extra academic papers the user never supplied.
- Writing disconnected book-report paragraphs one source at a time.
- Overstating small-sample findings as universal proof.
