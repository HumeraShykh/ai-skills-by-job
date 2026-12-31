# Example: Messy Table Cleaner

## Example input
App: Google Sheets. Export of workshop sign-ups. Columns: Name, Email, Signup date, Workshop, Phone.
Sample rows: "  amina  khan" | Amina.Khan@example.com | 03/04/2026 | pottery  | 07700 900123 ;; "Ben Carter" | ben.carter@example.com | 2026-04-03 | Pottery | 07700900456
"ben carter" | ben.carter@example.com | April 3, 2026 | Pottery | 07700 900456 ;; "Chloe Diaz" | chloe@example | 13/04/2026 | glaze workshop |
Used for: attendance lists and emailing participants. Dates should be day/month/year.

## Example output
### Problems Found

| Column | Problem | Example |
| :--- | :--- | :--- |
| Name | Extra spaces and mixed casing | "  amina  khan" |
| Email | Mixed casing; one address missing a domain ending | Amina.Khan@example.com, chloe@example |
| Signup date | Three formats: 03/04/2026, 2026-04-03, April 3, 2026 | Row 2 and row 3 |
| Workshop | Inconsistent casing and spacing | "pottery " and "Pottery" |
| Phone | Spaces vary; one blank | 07700900456 |
| Whole row | Ben Carter appears twice with the same email | Rows 2 and 3 |

### Cleanup Steps
1. Duplicate the tab and name the copy "Raw backup".
2. Name: in a helper column use ``=PROPER(TRIM(A2))`` to remove extra spaces and fix casing.
3. Email: use ``=LOWER(TRIM(B2))`` so addresses match reliably.
4. Signup date: convert text dates with ``=DATEVALUE(C2)`` where possible; for values like 2026-04-03 stored as text, split the parts. Then format the column as day/month/year. Because 03/04/2026 could be read as 3 April or 4 March, confirm the source uses day-first order.
5. Workshop: use ``=PROPER(TRIM(D2))`` so "pottery" and "Pottery" match.
6. Phone: remove spaces with ``=SUBSTITUTE(E2, " ", "")`` and keep the leading zero by formatting the column as plain text.
7. Paste helper columns as values over the originals once checked.

### Duplicate Decision
Flag rows where the email repeats with ``=COUNTIF($B$2:$B, B2)>1``. Ben Carter's two rows share an email and workshop, so they look like a repeat sign-up; confirm before deleting one, and keep the earliest signup date.

### Final Checks
- Compare row counts before and after cleaning.
- List emails that do not contain a dot after @, such as chloe@example, for follow-up.
- Check that no signup dates are blank or show as text.
- Confirm workshop names now have one spelling each.
