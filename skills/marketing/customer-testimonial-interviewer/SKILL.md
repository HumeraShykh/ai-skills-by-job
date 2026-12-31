---
name: customer-testimonial-interviewer
description: "Creates short, natural interview questions to ask happy customers and turns their raw replies into clean, permission-ready quotes. Use when collecting authentic social proof for a website or proposal."
---

# Customer Testimonial Interviewer

## When to use
- Happy clients want to write a testimonial but do not know what to say beyond 'Great job!'.
- You have raw email praise or call notes and want to tighten them into a clean quote for client approval.
- You want specific, believable testimonials without putting words in anyone's mouth.

## Inputs to ask for
1. Mode: either 'Prepare questions' (give your product/service) OR 'Polish raw notes' (paste the customer's exact words).
2. Where the quote will appear (homepage, case study, or proposal).
3. Customer's name and role/context (if polishing).

## Steps
1. If preparing questions: write 5 short, open-ended questions covering Before, Hesitation, Experience, Specific Result, and Who They Would Recommend It To, plus a 3-line invite email.
2. If polishing raw notes: tighten grammar and filler words ('um', 'like') strictly without changing meaning or inventing facts.
3. Offer 2 lengths from the raw reply: a 1-sentence pull quote and a 3-sentence full testimonial.
4. Always include a short approval message the user can send back to the customer before publishing.
5. Verify that every word in a polished quote stays faithful to the customer's actual statement.

## Output format
Return a Markdown pack with:
- For questions mode: `### Invite Note` + `### 5 Short Questions`
- For polish mode: `### Pull Quote (1 Sentence)` + `### Full Testimonial` + `### Client Approval Note`
Target length: 180 to 320 words.

## Quality checklist
- [ ] Questions avoid leading phrasing that pushes fake praise.
- [ ] Polished quotes never invent numbers, results, or feelings not in the raw text.
- [ ] An explicit customer approval message is included before publishing.
- [ ] Output is concise and immediately usable.

## Avoid
- Fabricating testimonials or exaggerating a customer's words.
- Sending customers a 20-question survey they will ignore.
- Publishing edited quotes without asking the customer to sign off first.
