---
name: schema-markup-generator
description: "Generates valid JSON-LD structured data for common page types such as Article, FAQPage, LocalBusiness, Product, Event or BreadcrumbList, using only details visible on the page, and explains how to test it. Use when adding structured data so search engines can read key page details accurately."
license: MIT
metadata:
  version: "1.0.0"
---

# Schema Markup Generator

## When to use
- A page has clear details, such as an event date or product price, that could be described with structured data.
- Existing structured data shows errors or does not match the page content.
- A developer or site owner needs JSON-LD ready to paste into a page.

## Inputs to ask for
1. The page type and URL.
2. The page content or visible details to include.
3. Business, author or organisation details if relevant.
4. Any existing structured data.

## Steps
1. Choose the schema type that matches the page's main content.
2. Include only information visible on the page; do not add ratings, prices or details that are not shown.
3. Fill required and recommended properties for the chosen type.
4. Use correct formats: ISO 8601 dates, full URLs, and currency codes for prices.
5. For FAQPage, include only questions and answers shown on the page, and note that search features for FAQ markup are limited to certain sites.
6. Check the JSON syntax: quotes, commas and brackets.
7. Suggest testing with a structured data testing tool and checking search console reports.
8. List missing details needed to complete the markup.

## Output format
Return a Markdown result with:
- `### Schema Type` (chosen type and reason)
- `### JSON-LD` (code block)
- `### Testing Steps` (bullets)
- `### Missing Details` (bullets, or "None")
Target length: 200 to 420 words.

## Quality checklist
- [ ] The schema type matches the page content.
- [ ] All markup details are visible on the page.
- [ ] Dates, URLs and prices use correct formats.
- [ ] JSON syntax is valid.

## Avoid
- Adding fake reviews or ratings.
- Marking up content that is hidden from visitors.
- Promising rich results.
- Using a schema type that does not fit the page.
- Missing details (schema markup generator): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
