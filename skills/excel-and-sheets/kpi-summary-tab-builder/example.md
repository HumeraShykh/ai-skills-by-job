# Example: KPI Summary Tab Builder

## Example input
App: Google Sheets. Raw tab "Orders": A Order date, B Channel (Online, Market stall, Wholesale), C Items, D Order value, E Refunded (Yes/No).
Audience: the owner, reviewing monthly. Wants: total revenue, number of orders, average order value, refunds, split by channel, compared with the previous month.

## Example output
### Summary Purpose
Give the owner a one-page monthly view of sales, orders and refunds by channel, compared with the previous month, that updates when the selected month changes.

### Metrics
Assume a selector cell B2 on the Summary tab holding the first day of the chosen month, and exclude refunded orders from revenue.

| Metric | Definition | Formula | Comparison |
| :--- | :--- | :--- | :--- |
| Revenue | Order value of non-refunded orders in the month | `=SUMIFS(Orders!$D:$D, Orders!$A:$A, ">="&$B$2, Orders!$A:$A, "<"&EDATE($B$2,1), Orders!$E:$E, "No")` | Previous month and difference |
| Orders | Non-refunded orders in the month | `=COUNTIFS(Orders!$A:$A, ">="&$B$2, Orders!$A:$A, "<"&EDATE($B$2,1), Orders!$E:$E, "No")` | Previous month |
| Average order value | Revenue divided by orders | `=IFERROR(Revenue/Orders, 0)` | Previous month |
| Refunded orders | Orders marked Yes in column E | `=COUNTIFS(Orders!$A:$A, ">="&$B$2, Orders!$A:$A, "<"&EDATE($B$2,1), Orders!$E:$E, "Yes")` | Previous month |
| Revenue by channel | Revenue for each channel | Same as Revenue, plus `Orders!$B:$B` equal to the channel name | Share of total revenue |

### Layout
- Row 1 to 2: title "Monthly Sales Summary" and the month selector in B2.
- Rows 4 to 7: four metric rows showing this month, previous month and the difference.
- Rows 9 to 12: channel table with revenue, orders and share of revenue.
- Rows 14 to 20: month-by-month revenue for the last six months.

### Data Checks
- Count orders with blank dates: `=COUNTBLANK(Orders!A2:A)`.
- Count rows with a refund value other than Yes or No.
- Show the latest order date so the owner knows the data is current.

### Gaps
- None, if refunded orders should be excluded from revenue; confirm this definition with the owner.
