# Example: Pivot Table Setup Guide

## Example input
App: Excel. Table "Orders" with columns: Order ID, Order date, Channel (Online, Market stall, Wholesale), Product category, Quantity, Order value, Refunded (Yes/No). About 1,200 rows for 2026.
Question: How much revenue did each channel bring in each month, excluding refunded orders?

## Example output
### Question Answered
Show monthly revenue for each sales channel in 2026, excluding refunded orders.

### Data Preparation
- Confirm there is one header row and no blank rows inside the table.
- Check that Order date contains real dates, not text.
- Convert the range to an Excel table (Ctrl+T) so the pivot includes new rows after a refresh.

### Pivot Setup

| Area | Field | Setting |
| :--- | :--- | :--- |
| Rows | Order date | Group by Months |
| Columns | Channel | Show Online, Market stall, Wholesale |
| Values | Order value | Sum, formatted as currency |
| Filters | Refunded | Set to No |

### Build Steps
1. Click inside the Orders table and choose Insert > PivotTable, then place it on a new worksheet.
2. Drag Order date to Rows, Channel to Columns, Order value to Values and Refunded to Filters.
3. Check that Values shows Sum of Order value; if it shows Count, change the field setting to Sum.
4. Right-click a date in the pivot and choose Group, then select Months (and Years if the data spans more than one year).
5. In the Refunded filter, select No.
6. Apply currency formatting to the values.

### Check the Result
- Compare the pivot grand total with ``=SUMIFS(Orders[Order value], Orders[Refunded], "No")`` on the source table; they should match.
- Refresh the pivot after adding new orders.
