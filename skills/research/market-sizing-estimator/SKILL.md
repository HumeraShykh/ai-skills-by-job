---
name: market-sizing-estimator
description: "Walks through a transparent bottom-up estimate of how many customers a niche could include and how many a small business might realistically reach, labelling every assumption, source and range. Use when sizing a market for a business plan, grant application, pitch or product decision without inflated top-down claims."
license: MIT
metadata:
  version: "1.0.0"
---

# Market Sizing Estimator

## When to use
- A business plan or grant application asks how large the potential market is.
- You want to check whether a niche has enough customers for a small business.
- Existing market figures are vague or based on broad top-down percentages.

## Inputs to ask for
1. The product or service, price and location or market area.
2. Who the likely customers are.
3. Any data you have, such as population figures, lists or past sales.
4. Capacity limits, such as hours or stock.

## Steps
1. Define the customer clearly: who, where and how often they buy.
2. Start from a countable base, such as households or businesses in the area, using supplied figures or marking them as needed.
3. Apply filters step by step, such as share likely to need the product, and label each filter as data or assumption.
4. Calculate a range rather than a single number, using low and high assumptions.
5. Estimate reachable customers based on capacity and realistic access, not the whole market.
6. Convert customers to revenue only if price and purchase frequency are known.
7. List assumptions that most affect the result and how to check them.
8. State limits clearly.

## Output format
Return a Markdown estimate with:
- `### Customer Definition` (1 to 2 sentences)
- `### Calculation` table: `Step | Low | High | Basis`
- `### Reachable Customers` (range and reasoning)
- `### Revenue Range` (if price is known)
- `### Assumptions to Check` (bullets)
Target length: 220 to 420 words.

## Quality checklist
- [ ] Every figure is labelled as supplied data or assumption.
- [ ] The estimate uses a bottom-up calculation.
- [ ] Results are shown as ranges.
- [ ] Reach is limited by capacity and access.

## Avoid
- Using broad top-down percentages without support.
- Presenting assumptions as facts.
- Ignoring capacity limits.
- Presenting estimates as certain demand.
- Missing details (market sizing estimator): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
