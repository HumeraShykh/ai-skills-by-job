# Example: Sheet Comparison Reconciler

## Example input
App: Excel. List A "Invoices": A Invoice no, B Client, C Amount. List B "Bank": A Date, B Reference, C Amount received.
The bank reference usually contains the invoice number, but sometimes with spaces or lowercase. Find unpaid invoices, bank payments that match no invoice, and payments with a different amount.

## Example output
### Matching Key
Use the invoice number. Because bank references may include extra text, spaces or lowercase letters, create a cleaned key on the Bank sheet that extracts the invoice number pattern, or at least removes spaces and applies UPPER. Check that invoice numbers are unique in Invoices.

### Helper Columns

| Column | Purpose | Formula |
| :--- | :--- | :--- |
| Invoices D | Cleaned invoice key | ``=UPPER(SUBSTITUTE(A2, " ", ""))`` |
| Bank D | Cleaned reference key | ``=UPPER(SUBSTITUTE(B2, " ", ""))`` |
| Invoices E | Payment found in Bank | ``=IF(COUNTIF(Bank!$D:$D, "*"&D2&"*")>0, "Found", "Missing")`` |
| Invoices F | Amount received | ``=SUMIF(Bank!$D:$D, "*"&D2&"*", Bank!$C:$C)`` |
| Bank E | Invoice found | ``=IF(SUMPRODUCT(--ISNUMBER(SEARCH(Invoices!$D$2:$D$200, D2)))>0, "Found", "No invoice")`` |

### Status Rules
- Matched: payment found and amount received equals invoice amount.
- Value mismatch: payment found but amount received differs from invoice amount.
- Missing in Bank: invoice has no matching payment.
- No invoice: bank payment does not contain any invoice number.

### Summary Counts
- Unpaid invoices: ``=COUNTIF(Invoices!E:E, "Missing")``
- Mismatched amounts: ``=SUMPRODUCT((Invoices!E2:E200="Found")*(Invoices!F2:F200<>Invoices!C2:C200))``
- Unmatched bank payments: ``=COUNTIF(Bank!E:E, "No invoice")``

### Follow-Up Actions
- Missing in Bank: check whether payment arrived under another reference before sending a reminder.
- Value mismatch: check for partial payments, fees or combined payments covering several invoices.
- No invoice: review the payment reference and match it manually if it belongs to an invoice.
- Keep both source lists unchanged and record decisions in a notes column.
