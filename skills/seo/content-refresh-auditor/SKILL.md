---
name: content-refresh-auditor
description: "Reviews an older published article and creates a prioritized update checklist to fix outdated facts, fill reader gaps, and tighten structure. Use when updating aging blog posts instead of writing new ones from scratch."
---

# Content Refresh Auditor

## When to use
- A once-helpful article from 2 or 3 years ago has outdated dates, tools, or advice.
- You want to refresh existing content without rewriting everything unnecessarily.
- You need a clear editing brief for yourself or a freelance writer.

## Inputs to ask for
1. The full text (or detailed outline) of the existing article.
2. When it was last updated and its primary topic.
3. Any known changes in your industry, product, or reader questions since it was published.

## Steps
1. Audit the article for outdated years, dead references, superseded steps, or stale examples.
2. Check the opening 150 words: does it answer the reader's core question quickly or stall with throat-clearing?
3. Spot missing subtopics, unanswered follow-up questions, or thin sections that lack concrete examples.
4. Check formatting for mobile readability (long walls of text, missing subheadings, or absent summary boxes).
5. Group recommended edits into High-Impact Fixes, Content Additions, and Quick Polish.
6. Flag any factual claims or statistics that the author must re-verify against current primary sources.

## Output format
Return a Markdown audit with:
- `### Refresh Verdict` (Keep & Refresh vs. Major Rewrite + 2-sentence reason)
- `### Prioritized Update Checklist` table with columns: `Priority | Section | Issue Found | Specific Update`
- `### Facts to Re-Verify` (2 to 3 bullets)
Target length: 200 to 360 words.

## Quality checklist
- [ ] Recommendations cite specific parts of the submitted article.
- [ ] Outdated dates, examples, or gaps are clearly separated from minor style tweaks.
- [ ] Claims needing external fact-checking are explicitly flagged.
- [ ] No guaranteed traffic jumps are promised.

## Avoid
- Telling the user to just change the year in the title without improving the content.
- Recommending padding the article with extra fluff words to hit an arbitrary word count.
- Giving generic SEO advice unrelated to the actual text.
