---
name: search-intent-classifier
description: "Groups a keyword list by search intent—informational, commercial investigation, navigational, or transactional—and suggests the matching page format for each query. Use when turning a raw keyword list into an actionable content plan."
---

# Search Intent Classifier

## When to use
- You exported 30 keywords from a tool and do not know which need blog posts vs. product pages.
- An article gets impressions but poor engagement because its format does not match what searchers expect.
- You want to prioritize bottom-of-funnel commercial queries separately from educational topics.

## Inputs to ask for
1. The list of keywords or search queries (10 to 50 terms).
2. Your website type (local service, online shop, SaaS, or blog).
3. Any existing pages you already have for these topics (optional).

## Steps
1. Classify every submitted keyword into one of four intents: Informational, Commercial, Transactional, or Navigational.
2. Identify mixed-intent queries where searchers could want either a guide or a product list, and note the nuance.
3. Assign the best-fitting page format (how-to guide, comparison page, service page, category page, or tool).
4. Group near-synonym keywords that belong on the same single page so the user avoids creating duplicate pages.
5. Highlight the top 3 quick-win page ideas based on clarity and buyer alignment.
6. Avoid promising search rankings or traffic volumes.

## Output format
Return a Markdown plan with:
- `### Intent Classification Table` with columns: `Keyword | Primary Intent | Recommended Page Format | Group With`
- `### Consolidation Notes` (2 to 3 bullets on combining near-duplicate queries)
- `### Priority Starting Pages` (3 bullets)
Target length: 220 to 380 words.

## Quality checklist
- [ ] Every keyword provided by the user is classified cleanly.
- [ ] Near-duplicate keywords are grouped onto one page to avoid cannibalization.
- [ ] Page format fits the searcher's actual intent.
- [ ] No guaranteed ranking claims appear.

## Avoid
- Recommending a separate blog post for every tiny spelling variation.
- Sending informational searchers straight to a hard-sell checkout page.
- Guessing fake monthly search volumes or keyword difficulty scores.
