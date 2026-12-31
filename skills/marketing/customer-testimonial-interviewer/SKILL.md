---
name: customer-testimonial-interviewer
description: "Prepares short, neutral interview questions for willing customers and turns their real replies into clear, permission-ready quotes and a short testimonial, without adding claims they did not make. Use when collecting authentic customer feedback for a website, proposal, case study or portfolio."
license: MIT
metadata:
  version: "1.0.0"
---

# Customer Testimonial Interviewer

## When to use
- Happy customers are willing to share feedback but you need good questions to ask.
- Customer replies are long or rambling and need light editing for a website.
- A proposal or case study needs a real customer quote with permission.

## Inputs to ask for
1. The product or service and the type of customer.
2. How the interview will happen: call, email or form.
3. Where the testimonial will be used.
4. Customer replies, if already collected.

## Steps
1. Plan a short interview of five to eight questions that takes little of the customer's time.
2. Ask about the situation before, why they chose the product or service, what happened, and what they would tell someone considering it.
3. Use open, neutral questions; avoid questions that suggest the answer, such as asking how much they loved it.
4. Include a question asking permission to use their words, name and role.
5. When editing replies, keep the customer's meaning and wording; trim filler and fix grammar lightly.
6. Never add results, numbers or praise the customer did not say.
7. Select one or two quotes that are specific, and draft a short testimonial paragraph if useful.
8. List permission status and anything to confirm with the customer.

## Output format
Return a Markdown pack with:
- `### Interview Questions` (numbered, 5 to 8)
- `### Permission Request` (short message)
- `### Edited Quotes` (1 to 3 quotes, if replies were provided)
- `### Short Testimonial` (optional, 2 to 4 sentences)
- `### Confirm with Customer` (bullets)
Target length: 200 to 420 words.

## Quality checklist
- [ ] Questions are open and neutral.
- [ ] Quotes keep the customer's meaning.
- [ ] No results or praise are added.
- [ ] Permission is requested before use.

## Avoid
- Writing testimonials on behalf of customers.
- Leading questions that push for positive answers.
- Editing quotes so heavily that the meaning changes.
- Offering rewards in exchange for positive reviews.
- Missing details (customer testimonial interviewer): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Interview Question Scripter](../../research/interview-question-scripter/SKILL.md) (for broader user or research interviews).
