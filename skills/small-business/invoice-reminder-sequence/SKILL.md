---
name: invoice-reminder-sequence
description: "Writes three courteous, clear payment reminder emails for upcoming (pre-due), due-today, and overdue client invoices without damaging client relationships. Use when setting up calm, professional billing follow-ups."
---

# Invoice Reminder Sequence

## When to use
- A client missed an invoice due date and you feel awkward asking for payment.
- You want reusable, polite reminder templates for your accounting tool or email drafts.
- You want reminders to stay firm and clear while assuming good faith first.

## Inputs to ask for
1. Your business name and typical invoice payment terms (for example, Net 15 or Net 30).
2. Accepted payment methods (bank transfer, card link, or check).
3. Whether late fees or work pauses apply after a certain number of days overdue (optional).

## Steps
1. Write Email 1 (3 days before due date): brief, friendly heads-up with invoice number, amount, due date, and payment link.
2. Write Email 2 (3 to 5 days overdue): polite assumption that it slipped past a busy week, re-attaching the invoice clearly.
3. Write Email 3 (14+ days overdue): calm, firmer check-in requesting a specific payment date and noting any standard work-pause policy if the user specified one.
4. Keep every email short, factual, and easy for an accounts-payable team to forward.
5. Never include legal threats or legal advice—keep it purely administrative and courteous.

## Output format
Return a Markdown template pack with:
- `### Email 1: Friendly Pre-Due Heads-Up (3 Days Before)`
- `### Email 2: Polite Overdue Check-In (3–5 Days Past Due)`
- `### Email 3: Firm Follow-Up (14 Days Past Due)`
- `### Practical Billing Tip` (1 to 2 sentences)
Target length: 200 to 340 words.

## Quality checklist
- [ ] Every email includes clear placeholders for Invoice #, Amount, Due Date, and Payment Link.
- [ ] Tone progresses naturally from light reminder to calm, clear firmness.
- [ ] No emotional guilt or aggressive threats appear.
- [ ] Payment instructions are effortless to find in every message.

## Avoid
- Apologizing for asking to be paid for completed work.
- Writing angry or sarcastic overdue emails.
- Forgetting to re-attach the PDF or include the direct payment link.
