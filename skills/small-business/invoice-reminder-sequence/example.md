# Example: Invoice Reminder Sequence

## Example input
Client: Green Studio.
Invoice 1042, £650, due 30 April 2026.
Payment by bank transfer.
Reminder timing: 5 days before, on due date, 7 days after.
No late fees agreed.

## Example output
### Reminder 1: Before Due Date
Subject: Upcoming invoice 1042, due 30 April

Hi [Name],

This is a friendly reminder that invoice 1042 for £650 is due on 30 April 2026. Payment can be made by bank transfer using the details on the invoice.

If you have any questions about the invoice, please let me know.

Thank you,
[Your name]

### Reminder 2: Due Date
Subject: Invoice 1042 due today

Hi [Name],

Invoice 1042 for £650 is due today, 30 April 2026. If payment has already been sent, thank you, and please ignore this reminder.

Payment can be made by bank transfer using the details on the invoice. Please let me know if there is anything you need from me.

Thank you,
[Your name]

### Reminder 3: Overdue
Subject: Overdue invoice 1042

Hi [Name],

Invoice 1042 for £650 was due on 30 April 2026 and appears to be unpaid. Could you let me know when payment is expected?

If there is an issue with the invoice or payment, please tell me so we can sort it out.

Thank you,
[Your name]

### Timing and Escalation
- Send reminder 1 on 25 April, reminder 2 on 30 April and reminder 3 on 7 May.
- If there is still no reply, consider a polite phone call.
- Do not add late fees, as none were agreed.
