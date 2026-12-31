---
name: form-friction-reducer
description: "Audits a contact, signup, quote or booking form field by field, decides which fields to keep, merge, make optional or move later, and rewrites labels and errors. Use when visitors open a form but few submit it, or when planning a new form that should stay short."
license: MIT
metadata:
  version: "1.0.0"
---

# Form Friction Reducer

## When to use
- A form gets visits but few submissions and may ask too much.
- A new quote, booking or signup form should be short.
- Users report confusing labels, unclear errors or unexpected requirements.

## Inputs to ask for
1. The form's purpose and what happens after submitting.
2. Current fields, required fields and any helper text.
3. Who fills it in, and on which device.
4. Fields required by law, payment, delivery or connected tools.

## Steps
1. Name the action the submission enables; fields not needed for it are removal candidates.
2. Give each field one decision: keep, optional, merge, default, later or remove.
3. Keep a field only if needed to reply, deliver, price the request or meet a stated requirement.
4. Prefer one name field over split names, and one message box over several dropdowns.
5. Make labels visible, above the field and plain; placeholder text is not a label.
6. Match input types to data so phones show the right keyboard, and allow paste.
7. Rewrite errors to say what is wrong and how to fix it, beside the field.
8. Name the result on the submit button, and say what happens next.

## Output format
Return a Markdown audit with:
- `### Form Goal` (1 to 2 sentences)
- `### Field Decisions` table: `Field | Decision | Reason` (Decision is Keep, Optional, Merge, Default, Later or Remove)
- `### Revised Field List` (numbered: label, input type, required or optional)
- `### Labels, Errors and Button` (rewritten labels, 2 to 3 errors, submit button)
Target length: 220 to 400 words.

## Quality checklist
- [ ] Every field decision is tied to the form's purpose.
- [ ] Fields required for legal, payment or delivery reasons are kept.
- [ ] Labels are visible and written in plain words.
- [ ] Error messages explain how to fix the problem.
- [ ] The submit button names the result of submitting.

## Avoid
- Removing fields the business genuinely needs to respond or deliver.
- Making every field optional without naming the essential ones.
- Using placeholder text as the only label.
- Adding account creation to a simple contact form.
- Missing details (form friction reducer): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
