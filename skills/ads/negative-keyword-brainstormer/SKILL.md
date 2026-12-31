---
name: negative-keyword-brainstormer
description: "Generates categorised lists of irrelevant search terms to consider as negative keywords in paid search campaigns, explains match types and review steps, and warns about negatives that could block relevant traffic. Use when launching a Google or Microsoft Ads campaign or cleaning wasted spend from search term reports."
license: MIT
metadata:
  version: "1.0.0"
---

# Negative Keyword Brainstormer

## When to use
- A new search campaign needs an initial negative keyword list.
- Search term reports show ads appearing for irrelevant searches.
- Ads attract job seekers, freebie seekers or unrelated meanings of a keyword.

## Inputs to ask for
1. The product or service and campaign keywords.
2. Search term report, if available.
3. Locations, audiences or intents that are not relevant.
4. Words with multiple meanings.

## Steps
1. Understand what the business offers and who it serves.
2. Identify irrelevant intents: jobs, free, DIY, courses, used, definitions, unrelated products.
3. Review search term reports for actual irrelevant queries.
4. Group negatives by category.
5. Suggest match types carefully: broad negatives block queries containing the term, phrase and exact negatives are narrower.
6. Check that negatives do not block relevant searches, such as free delivery if offered.
7. Suggest adding negatives at campaign or ad group level as appropriate.
8. Recommend reviewing search terms regularly.

## Output format
Return a Markdown list with:
- `### Summary` (1 to 2 sentences)
- `### Negative Keyword Ideas` table: `Category | Negative Keywords | Suggested Match Type | Reason`
- `### Check Before Adding` (bullets)
Target length: 200 to 420 words.

## Quality checklist
- [ ] Negatives are grouped by category.
- [ ] Match types are suggested with care.
- [ ] Negatives that could block relevant traffic are flagged.
- [ ] Search term review is recommended.

## Avoid
- Adding broad negatives that block relevant searches.
- Copying generic lists without considering the business.
- Treating the list as final without reviewing search terms.
- Blocking competitor names without a deliberate decision.
- Missing details (negative keyword brainstormer): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
