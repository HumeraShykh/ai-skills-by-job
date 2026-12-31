# Example: Monthly Tracker Designer

## Example input
App: Google Sheets. Track freelance client invoices and monthly income for a solo designer. Need to see: total invoiced this month, total paid, total unpaid, and overdue count.

## Example output
### Tab Structure
- **`Summary`**: Top-level monthly totals pulled automatically from `Log` (no manual typing here).
- **`Log`**: One row per invoice for the entire year; filter by month anytime.
- **`Lists`**: Holds fixed dropdown values for Status and Service Type so spelling stays consistent.

### Log Tab Columns

| Col | Header | Input Type | Notes or Formula |
| :--- | :--- | :--- | :--- |
| A | Invoice_No | Manual | e.g., `INV-2026-01` |
| B | Client_Name | Manual | Client or company name |
| C | Service_Type | Dropdown | Pull from `Lists!A2:A10` |
| D | Issue_Date | Date | Format `YYYY-MM-DD` |
| E | Due_Date | Date | Format `YYYY-MM-DD` |
| F | Amount | Currency | Invoice total |
| G | Status | Dropdown | Pull from `Lists!B2:B5` |
| H | Overdue_Flag | Formula | `=IF(AND(G2<>"Paid", E2<TODAY(), E2<>""), "Overdue", "")` |

### Dropdown Lists (Lists Tab)
- **Column A (Service_Type):** Brand Design, Web Design, Retainer, Consultation
- **Column B (Status):** Draft, Sent, Paid, Void

### Summary Tab Metrics
Put the target month's first day (e.g., `2026-04-01`) in cell `B1` of `Summary`:

| Metric | Formula |
| :--- | :--- |
| Total Invoiced (Month) | `=SUMIFS(Log!F:F, Log!D:D, ">="&B1, Log!D:D, "<="&EOMONTH(B1,0), Log!G:G, "<>Void")` |
| Total Paid (Month) | `=SUMIFS(Log!F:F, Log!D:D, ">="&B1, Log!D:D, "<="&EOMONTH(B1,0), Log!G:G, "Paid")` |
| Total Unpaid (All) | `=SUMIFS(Log!F:F, Log!G:G, "Sent")` |
| Overdue Count | `=COUNTIF(Log!H:H, "Overdue")` |
