# Example: Monthly Tracker Designer

## Example input
App: Google Sheets. Need: a monthly expense tracker for a small ceramics studio.
Updated by: the owner, weekly. Categories: clay and materials, glazes, kiln firing, packaging, market fees, tools, other.
Questions: How much did we spend this month? Which category is highest? Are we within the monthly budget of £900?
Also wants to note payment method and whether a receipt was saved.

## Example output
### Tracker Purpose
Track studio spending each week so the owner can see monthly totals, the highest spending category and whether spending stays within the £900 monthly budget.

### Tabs

| Tab | Purpose |
| :--- | :--- |
| Expenses | One row per purchase |
| Lists | Category and payment method options |
| Summary | Monthly totals, category breakdown and budget check |

### Log Columns

| Column | Header | Type | Entry Rule or Dropdown |
| :--- | :--- | :--- | :--- |
| A | Date | Date | Must be a valid date |
| B | Description | Text | Short note, required |
| C | Category | Dropdown | From Lists!A2:A8 |
| D | Amount | Currency (£) | Number greater than 0 |
| E | Payment method | Dropdown | Card, Bank transfer, Cash |
| F | Receipt saved | Dropdown | Yes, No |
| G | Month | Formula | ``=IF(A2="", "", TEXT(A2, "yyyy-mm"))`` |

### Summary Formulas
- Month selector in Summary!B2, entered as yyyy-mm.
- Total this month: ``=SUMIF(Expenses!$G:$G, $B$2, Expenses!$D:$D)``
- Category total: ``=SUMIFS(Expenses!$D:$D, Expenses!$G:$G, $B$2, Expenses!$C:$C, A6)`` copied down the category list.
- Budget remaining: ``=900 - total_this_month``, shown in red when below 0.
- Missing receipts: ``=COUNTIFS(Expenses!$G:$G, $B$2, Expenses!$F:$F, "No")``

### Setup Notes
- Apply data validation to Category, Payment method and Receipt saved using ranges on the Lists tab.
- Format column G as plain text and hide it if the owner prefers a cleaner log.
- Highlight rows with Receipt saved = No in light amber.
- Add new purchases as new rows at the bottom of Expenses; do not insert columns.
