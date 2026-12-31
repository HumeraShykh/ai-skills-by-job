---
name: title-and-meta-writer
description: "Writes clear HTML title tags and meta descriptions with character counts, matching search intent and page content, without truncation, clickbait or keyword stuffing. Use when launching new pages or rewriting titles and descriptions for pages that get impressions but few clicks."
license: MIT
metadata:
  version: "1.0.0"
---

# Title and Meta Writer

## When to use
- New pages need titles and meta descriptions before publishing.
- Existing titles are cut off in search results or do not describe the page.
- Several pages have similar titles and compete with each other.

## Inputs to ask for
1. The page content or summary, and page type.
2. The main query or topic.
3. Brand name and whether to include it.
4. Current title and meta description, if any.

## Steps
1. Identify the page's main topic and intent.
2. Write titles around 50 to 60 characters, putting the main topic near the start.
3. Add the brand at the end if useful and space allows.
4. Write meta descriptions around 140 to 160 characters that summarise the page and give a reason to visit.
5. Match the title to the page content; do not promise information the page does not contain.
6. Make each page's title unique across the site.
7. Avoid clickbait, all caps and repeated keywords.
8. Provide character counts and alternatives.

## Output format
Return a Markdown set with:
- `### Title Options` table: `Title | Characters | Note`
- `### Meta Description Options` table: `Meta Description | Characters | Note`
- `### Recommendation` (chosen pair and reason)
Target length: 180 to 380 words.

## Quality checklist
- [ ] Titles and descriptions fit typical display lengths.
- [ ] The main topic appears near the start of the title.
- [ ] Descriptions summarise the page accurately.
- [ ] Character counts are shown, and both tables include the Note column.

## Avoid
- Writing clickbait titles.
- Stuffing keywords.
- Using the same title on several pages.
- Promising click-through improvements.
- Missing details (title and meta writer): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Article Heading Optimizer](../article-heading-optimizer/SKILL.md) (for the headings inside the article); [Search Intent Classifier](../search-intent-classifier/SKILL.md) (to check the intent behind the target keyword).
