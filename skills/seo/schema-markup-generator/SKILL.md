---
name: schema-markup-generator
description: "Generates clean, valid JSON-LD structured data for common webpage types (Article, FAQPage, LocalBusiness, Product, or HowTo) ready to paste into a page header. Use when helping search engines read key page details accurately."
---

# Schema Markup Generator

## When to use
- You want to add valid JSON-LD schema to a local business, product, or FAQ page without writing code from scratch.
- You want to double-check required fields so Google's Rich Results Test passes cleanly.
- You need schema that strictly mirrors visible on-page content.

## Inputs to ask for
1. Schema type needed (Article, FAQPage, LocalBusiness, Product, or Event).
2. Exact visible facts from the webpage (title, URL, business address/hours, price/currency, or Q&A pairs).
3. Brand or author name.

## Steps
1. Verify that every field to be placed in JSON-LD matches factual details visible on the page.
2. Generate clean, properly escaped JSON-LD wrapped in a `<script type="application/ld+json">` block using `https://schema.org`.
3. Include all recommended properties for the chosen type without inventing missing ratings, prices, or review counts.
4. Flag any missing recommended URL or image field clearly so the user fills in their exact live URL.
5. Provide a 2-step validation instruction using Google's Rich Results Test or Schema Markup Validator.

## Output format
Return a Markdown block with:
- `### Copy-Paste JSON-LD` (fenced `html` code block containing valid JSON-LD)
- `### Fields to Double-Check` (2 to 3 short bullets)
- `### How to Validate` (2 numbered steps)
Target length: 180 to 340 words.

## Quality checklist
- [ ] JSON syntax is 100% valid (proper quotes, commas, and brackets).
- [ ] No fake star ratings, aggregate reviews, or unverified prices are invented.
- [ ] Schema type matches the actual webpage content.
- [ ] Validation step is included before publishing.

## Avoid
- Fabricating `AggregateRating` or fake reviews inside Product or LocalBusiness schema.
- Adding FAQPage schema for questions that do not appear visibly on the page.
- Leaving trailing commas that break JSON parsing.
