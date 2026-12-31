---
name: faq-section-builder
description: "Turns scattered customer questions into a clear, scannable website FAQ section grouped by topic. Use when you want to answer common buyer doubts on a product or service page and cut down repetitive support emails."
---

# FAQ Section Builder

## When to use
- You answer the same 8 questions in email or DMs every week.
- A product or service page needs a concise FAQ block near the bottom.
- Your existing FAQ answers are too long and sound stiff or defensive.

## Inputs to ask for
1. Your product, service, or business type.
2. 5 to 12 real questions customers ask (or rough notes of common doubts).
3. Key factual policies (pricing model, turnaround time, refunds, or support hours).

## Steps
1. Rewrite each question in the exact first-person phrasing a real customer would use.
2. Group questions into 2 or 3 clear themes (such as Getting Started, Pricing, or Delivery) if there are more than 6.
3. Answer each question directly in the first sentence ('Yes', 'No', or the exact number), then add 1 to 2 sentences of helpful detail.
4. Flag any policy detail the user did not supply so nothing is guessed.
5. Order the most common deal-breaker questions first.
6. End with a short fallback line pointing readers to contact support if their question is not listed.

## Output format
Return a Markdown FAQ block with:
- `### Frequently Asked Questions` grouped by theme if over 6 items
- Each question as a bold heading (`**Question?**`) followed by a 2-to-3-sentence answer
- `### Still Have a Question?` (1-sentence contact fallback)
Target length: 220 to 420 words.

## Quality checklist
- [ ] Every answer opens with a direct answer in sentence one.
- [ ] Questions sound like real customers, not marketing slogans.
- [ ] No policies, prices, or timelines are invented.
- [ ] Each answer stays under 60 words for easy mobile scanning.

## Avoid
- Using FAQ questions as disguised sales pitches ('Why are we the best?').
- Writing 150-word paragraphs inside accordion boxes.
- Hiding important limitations behind vague wording.
