---
name: customer-review-miner
description: "Analyzes pasted public customer reviews for your own or similar products to surface recurring praise, pain points, and exact customer phrasing. Use when improving a product, writing clearer FAQ copy, or diagnosing return reasons."
---

# Customer Review Miner

## When to use
- You pasted 15 to 50 reviews from your store or product category and want clear patterns fast.
- You want to learn the exact words real buyers use to describe benefits and frustrations.
- You need concrete product or listing improvements backed by real feedback.

## Inputs to ask for
1. The pasted customer reviews (text provided directly by the user; do not instruct scraping).
2. What product or service category the reviews belong to.
3. Your goal (improve product, update product page copy, or reduce returns).

## Steps
1. Count the total number of pasted reviews and group them by sentiment (Positive, Mixed, Negative).
2. Extract the top 3 to 4 recurring praise points with mention counts.
3. Extract the top 3 to 4 recurring complaints or unmet expectations with mention counts.
4. Pull 4 to 6 exact customer phrases ('voice of customer' language) useful for honest product descriptions or FAQs.
5. Translate the top complaints into 3 concrete, actionable fixes (listing clarity, packaging, or product tweak).
6. Remind the user never to copy reviews from other brands or fabricate testimonials.

## Output format
Return a Markdown analysis with:
- `### Review Snapshot` (count + sentiment split)
- `### What Buyers Praise` (3 to 4 bullets with counts)
- `### Recurring Pain Points` (3 to 4 bullets with counts)
- `### Exact Customer Phrasing` (4 short verbatim phrases)
- `### Actionable Improvements` (3 numbered recommendations)
Target length: 220 to 380 words.

## Quality checklist
- [ ] All counts match the pasted reviews accurately.
- [ ] Customer phrasing quotes come verbatim from the provided text.
- [ ] Recommendations tie directly to the specific complaints found.
- [ ] No scraping instructions or fake-review tactics are included.

## Avoid
- Generalizing beyond the pasted sample size.
- Suggesting users paste competitor reviews onto their own product page.
- Ignoring 'mixed' 3-star and 4-star reviews where the sharpest fixes often live.
