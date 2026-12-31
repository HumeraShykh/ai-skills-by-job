# Example: KPI Summary Tab Builder

## Example input
App: Excel. Raw tab 'Orders' has Date (A:A), Order_ID (B:B), Customer_Type ('New'/'Repeat' in C:C), Revenue (D:D). Build a monthly Summary tab showing Total Revenue, Order Count, Average Order Value, and Repeat Customer Share for a selected month.

## Example output
### Layout Map
- **Zone 1 (Rows 1–3):** Title in `A1` (`Monthly Sales Summary`), editable Month Start Date in `B3` (enter first of the month, e.g., `2026-04-01`, formatted `mmm yyyy`).
- **Zone 2 (Rows 5–6):** Four KPI cards across `A5:D6` (Labels in row 5, formulas in row 6).
- **Zone 3 (Rows 9–21):** 12-month trend table (`A9:C21`) listing Month, Revenue, and Orders, plus a short Notes box in `E9:G14`.

### KPI Formulas
Assuming `B3` holds the selected month start date (e.g., `2026-04-01`):

| Cell | Metric | Formula | Number Format |
| :--- | :--- | :--- | :--- |
| `A6` | Total Revenue | `=SUMIFS(Orders!D:D, Orders!A:A, ">="&$B$3, Orders!A:A, "<="&EOMONTH($B$3,0))` | `$#,##0` |
| `B6` | Order Count | `=COUNTIFS(Orders!A:A, ">="&$B$3, Orders!A:A, "<="&EOMONTH($B$3,0))` | `#,##0` |
| `C6` | Avg Order Value | `=IF(B6=0, 0, A6/B6)` | `$#,##0.00` |
| `D6` | Repeat Order Share | `=IF(B6=0, 0, COUNTIFS(Orders!A:A, ">="&$B$3, Orders!A:A, "<="&EOMONTH($B$3,0), Orders!C:C, "Repeat")/B6)` | `0.0%` |

### Recommended Chart
Insert one **Clustered Column Chart** from `A9:B21` (Month vs. Revenue) positioned cleanly to the right of the trend table. Keep gridlines light and remove the legend since there is only one series.
