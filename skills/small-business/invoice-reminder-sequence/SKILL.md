---
name: invoice-reminder-sequence
description: "Writes courteous payment reminder emails for upcoming, due and overdue client invoices, with clear invoice details, payment instructions and escalating firmness while keeping the relationship respectful. Use when setting up professional billing follow-ups or chasing late payments calmly."
license: MIT
metadata:
  version: "1.0.0"
---

# Invoice Reminder Sequence

## When to use
- Client invoices are due soon or overdue and need reminders.
- Payment reminders are inconsistent or sound awkward.
- You want a standard sequence that stays polite.

## Inputs to ask for
1. Invoice number, amount, due date and client name.
2. Payment methods and instructions.
3. Reminder timing preferences.
4. Any late payment terms agreed.

## Steps
1. Confirm invoice details before writing.
2. Write a friendly reminder before the due date.
3. Write a polite reminder on or just after the due date.
4. Write a firmer but respectful overdue reminder, asking for a payment date.
5. Include invoice number, amount, due date and payment instructions in each email.
6. Offer help if there is a problem with the invoice.
7. Mention late fees only if agreed in the contract.
8. Suggest when to escalate, such as a phone call.

## Output format
Return a Markdown sequence with:
- `### Reminder 1: Before Due Date`
- `### Reminder 2: Due Date`
- `### Reminder 3: Overdue`
- `### Timing and Escalation` (bullets)
Target length: 220 to 450 words.

## Quality checklist
- [ ] Each reminder includes invoice details and payment instructions.
- [ ] Tone becomes firmer gradually while staying respectful.
- [ ] Late fees are mentioned only if agreed.
- [ ] Escalation steps are suggested.

## Avoid
- Using threatening or shaming language.
- Adding late fees not agreed with the client.
- Sending reminders with incorrect invoice details.
- Giving legal advice about debt collection.
- Missing details (invoice reminder sequence): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
Related skills: [Customer Complaint Responder](../customer-complaint-responder/SKILL.md) (for replies to unhappy customers).
