---
name: form-friction-reducer
description: "Audits a website contact, signup, or quote form and trims unnecessary fields to make completion faster and clearer. Use when visitors open a form page but rarely submit it."
---

# Form Friction Reducer

## When to use
- Your quote or contact form asks 12 questions and almost nobody finishes it.
- Users submit incomplete or confusing details because field labels are unclear.
- You want to redesign a signup or inquiry form before launching a campaign.

## Inputs to ask for
1. The purpose of the form (contact, newsletter, quote request, or demo booking).
2. The exact list of fields currently on the form (and which are required).
3. What information your team genuinely needs before the first reply.

## Steps
1. Compare every existing field against what is truly needed for the very first reply.
2. Mark each field as Keep, Make Optional, Combine, or Remove, with a brief reason.
3. Rewrite unclear labels, helper hints, and placeholder examples in plain English.
4. Write a specific submit button label that states what happens next (instead of 'Submit').
5. Add a short reassurance line below the button setting reply-time and privacy expectations.
6. Arrange the final fields in a single-column order from easiest to most thoughtful.

## Output format
Return a Markdown audit with:
- `### Field-by-Field Review` table with columns: `Current Field | Decision | Reason`
- `### Streamlined Form Layout` (numbered list of final fields with exact labels and helper text)
- `### Button & Reassurance Line` (exact copy)
Target length: 200 to 360 words.

## Quality checklist
- [ ] Every removed or optional field has a practical reason.
- [ ] Final form uses a logical single-column progression.
- [ ] Submit button avoids generic 'Submit' text.
- [ ] Reassurance line sets an honest expectation without fake guarantees.

## Avoid
- Asking for phone number, company size, and mailing address when an email is enough.
- Using placeholder text instead of visible field labels.
- Writing condescending error or helper text.
