# Example: Search Intent Classifier

## Example input
Website: online store selling reusable water bottles. Keywords:
reusable water bottle, best reusable water bottles, stainless steel water bottle 1 litre, how to clean a reusable water bottle, water bottle with straw, buy insulated water bottle, Hydroflask vs reusable bottles, are plastic water bottles safe, water bottle for hiking.

## Example output
### Intent Summary
The list includes buying queries, comparison queries and informational questions. Product and category pages suit buying intent, while guides suit cleaning and safety questions.

### Keyword Groups

| Group | Keywords | Intent | Suggested Page Type | Existing or New |
| :--- | :--- | :--- | :--- | :--- |
| Reusable bottles | reusable water bottle | Commercial or transactional, mixed | Category page | Check existing category |
| Comparisons | best reusable water bottles, Hydroflask vs reusable bottles | Commercial investigation | Comparison or buying guide | New |
| Stainless steel | stainless steel water bottle 1 litre | Transactional | Product or filtered category page | Check existing products |
| Straw bottles | water bottle with straw | Transactional | Filtered category page | Check existing filters |
| Insulated bottles | buy insulated water bottle | Transactional | Category page | Check existing category |
| Hiking | water bottle for hiking | Commercial investigation | Use-case guide or collection | New |
| Cleaning | how to clean a reusable water bottle | Informational | How-to guide | New |
| Safety | are plastic water bottles safe | Informational | Explainer article | New |

### Mixed or Unclear Intent
- "reusable water bottle" may show category pages, product pages and guides; check the results before choosing.
- "water bottle for hiking" could be a collection or a guide.

### Priorities
- Start with category and product pages for transactional queries, as they match the store's sales goal.
- Add the cleaning guide to support customers and link to product pages.
- Write the comparison guide after checking which products can be compared fairly.
