---
name: content-refresh-auditor
description: "Reviews an older published article and produces a prioritised update plan that fixes outdated facts, fills reader gaps, improves structure and lists claims to re-verify. Use when an aging blog post or guide needs updating rather than being rewritten from scratch."
license: MIT
metadata:
  version: "1.0.0"
---

# Content Refresh Auditor

## When to use
- An article from a few years ago has outdated dates, tools, prices or advice.
- A post still gets visits but no longer answers current reader questions well.
- A writer needs a clear editing brief for updating existing content.

## Inputs to ask for
1. The article text or a detailed outline.
2. Publish or last updated date and the main topic.
3. Known changes in the industry, product or reader questions.
4. Performance notes, if available.

## Steps
1. Decide whether the topic is still relevant. If search intent has changed, recommend a rewrite or merge instead of small edits.
2. Find outdated years, discontinued tools, old prices, broken references and stale examples.
3. Check whether the opening answers the reader's main question quickly.
4. Identify missing subtopics or questions readers now ask.
5. Review structure and readability: long paragraphs, missing subheadings, unclear steps.
6. Group edits by priority: essential fixes, useful additions and minor polish.
7. List facts and figures that must be re-verified against current primary sources.
8. Suggest a new updated date only after meaningful changes are made.

## Output format
Return a Markdown audit with:
- `### Refresh Decision` (Keep and refresh, Rewrite, or Merge, with reason)
- `### Update Plan` table: `Priority | Section | Issue | Recommended Update`
- `### Facts to Re-Verify` (bullets)
Target length: 220 to 420 words.

## Quality checklist
- [ ] The refresh decision is explained.
- [ ] Recommendations refer to specific parts of the article.
- [ ] Essential fixes are separated from minor polish.
- [ ] Facts needing verification are listed.

## Avoid
- Changing only the year in the title and calling it updated.
- Adding filler to increase word count.
- Giving generic advice unrelated to the article.
- Promising traffic improvements.
- Missing details (content refresh auditor): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
