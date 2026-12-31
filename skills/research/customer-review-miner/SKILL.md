---
name: customer-review-miner
description: "Analyses pasted customer reviews for your own or comparable products to find recurring praise, complaints, feature requests and exact customer wording, with counts and representative quotes. Use when improving a product or listing, writing FAQ or product copy, or understanding returns and complaints."
license: MIT
metadata:
  version: "1.0.0"
---

# Customer Review Miner

## When to use
- You have a set of reviews and want to know which themes come up most.
- Product copy or FAQs should use the words customers actually use.
- Returns or complaints are rising and you want to see the reasons customers give.

## Inputs to ask for
1. The reviews, pasted as text, with star ratings if available.
2. Whether the reviews are for your product or comparable products.
3. The question you want answered, such as reasons for returns.
4. Any known product changes and when they happened.

## Steps
1. Remove duplicates and reviews that are clearly unrelated or spam, and note how many were removed.
2. Read all reviews once before coding, to see the range of topics.
3. Tag each review with one or more themes, such as quality, delivery, sizing, instructions or service.
4. Separate praise, complaints and requests within each theme.
5. Count reviews per theme and show counts against the total analysed.
6. Pick short representative quotes for each theme, copied exactly.
7. Note differences by rating or date if product changes are known.
8. Turn findings into practical implications, without claiming causes the reviews do not support.

## Output format
Return a Markdown analysis with:
- `### Overview` (reviews analysed, removed, and main finding)
- `### Themes` table: `Theme | Praise Count | Complaint Count | Representative Quote`
- `### Customer Language` (phrases customers use)
- `### Implications` (bullets)
- `### Limits` (bullets)
Target length: 220 to 420 words.

## Quality checklist
- [ ] Counts are based only on the pasted reviews.
- [ ] Quotes are copied exactly.
- [ ] Praise and complaints are separated.
- [ ] Limits of the sample are stated.

## Avoid
- Treating reviews as representative of all customers.
- Inventing reviews or quotes.
- Ignoring negative reviews that conflict with expectations.
- Collecting reviews in ways that break a site's terms.
- Missing details (customer review miner): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
Related skills: [Theme Extractor from Notes](../theme-extractor-from-notes/SKILL.md) (for interview transcripts, survey responses or feedback notes).
