---
name: faq-section-builder
description: "Turns scattered customer questions into a clear, scannable website FAQ section, with direct answers, sensible grouping and flagged gaps where a policy is missing. Use when a product or service page needs an FAQ block, support keeps answering the same questions, or an existing FAQ sounds long or defensive."
license: MIT
metadata:
  version: "1.0.0"
---

# FAQ Section Builder

## When to use
- The same questions arrive by email or DM weekly and the page does not answer them.
- A product, service or booking page needs a short FAQ near the decision point.
- An existing FAQ has long, vague or defensive answers that hide the policy.

## Inputs to ask for
1. The business and the page where the FAQ will appear.
2. 5 to 12 real customer questions or notes on common doubts.
3. Known policies: prices, timelines, refunds, delivery areas, support hours.
4. The action visitors should take afterwards.

## Steps
1. Rewrite each question in the words a customer would type, and merge duplicates.
2. Put decision-blocking questions first: price, timing, eligibility and refunds.
3. Answer in the first sentence with a direct yes, no, number or condition, then add brief detail.
4. If a policy was not supplied, mark the gap as [confirm ...] and list it for the owner.
5. With more than six questions, group them into two to four noun-named themes.
6. Keep answers under about 60 words; link to the full policy if more is needed.
7. Remove sales language and state limits plainly.
8. End with one fallback line using a contact method the business offers.

## Output format
Return a Markdown FAQ block with:
- `### Frequently Asked Questions` with bold theme labels when there are more than 6 questions
- Each question as a bold line, followed by a 1 to 3 sentence answer
- `### Details to Confirm` (missing policies, or "None")
- `### Contact Fallback` (1 sentence)
Target length: 220 to 420 words.

## Quality checklist
- [ ] Every answer gives the direct answer in its first sentence.
- [ ] Questions use customer wording rather than marketing phrasing.
- [ ] Missing prices, timelines or policies are flagged, never invented.
- [ ] Each answer stays short enough to scan on a phone.
- [ ] Limits and exclusions are stated plainly.

## Avoid
- Writing questions that are really sales pitches.
- Putting long paragraphs inside accordion items.
- Softening a limitation until customers cannot tell the policy.
- Inventing a support channel the business does not offer.
- Missing details (faq section builder): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
