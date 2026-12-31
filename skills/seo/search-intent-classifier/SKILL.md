---
name: search-intent-classifier
description: "Groups a keyword list by search intent, such as informational, commercial investigation, navigational or transactional, notes mixed or unclear intent, and suggests a matching page type for each group. Use when turning a raw keyword list into a content plan or deciding which page should target which query."
license: MIT
metadata:
  version: "1.0.0"
---

# Search Intent Classifier

## When to use
- You have a keyword list and need to decide what kind of page each query needs.
- Existing pages target keywords whose intent does not match the page format.
- You are planning content and want to avoid writing the same page for overlapping queries.

## Inputs to ask for
1. The keyword list, with search volumes if available.
2. The website type and what it offers.
3. Existing pages, if any.
4. Search results observations, if available.

## Steps
1. Read each keyword for intent signals: how, what and why suggest informational; best, review and comparison suggest commercial investigation; buy, price, near me and order suggest transactional; brand names suggest navigational.
2. Where possible, check the search results to confirm intent, because wording alone can mislead.
3. Mark mixed intent when results show several page types.
4. Group keywords with the same intent and topic into one page group.
5. Suggest a page type for each group, such as guide, comparison, product page, category page or local page.
6. Match groups to existing pages or mark them as new pages.
7. Prioritise groups by relevance to the business and available data.

## Output format
Return a Markdown plan with:
- `### Intent Summary` (2 sentences)
- `### Keyword Groups` table: `Group | Keywords | Intent | Suggested Page Type | Existing or New`
- `### Mixed or Unclear Intent` (bullets)
- `### Priorities` (bullets)
Target length: 220 to 420 words.

## Quality checklist
- [ ] Intent labels are based on query wording and results where available.
- [ ] Similar keywords are grouped into one page.
- [ ] Page types match intent.
- [ ] Mixed intent is flagged.

## Avoid
- Assigning intent from a single word without considering context.
- Creating separate pages for keywords with the same intent.
- Ignoring existing pages that already match.
- Promising rankings.
- Missing details (search intent classifier): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Topic Cluster Mapper](../topic-cluster-mapper/SKILL.md) (to plan pages around a core subject).
