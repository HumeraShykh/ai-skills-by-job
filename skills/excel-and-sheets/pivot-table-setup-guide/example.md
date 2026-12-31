# Example: Pivot Table Setup Guide

## Example input
App: Excel. Table headers: Order_ID, Order_Date, Channel, Category, Status, Units, Revenue. Question: show total Revenue and order count by Category for each month, excluding Status = 'Refunded'.

## Example output
### Before You Insert the Pivot Table
- Confirm your table has no blank header cells, merged cells, or manual total rows at the bottom.
- Click any cell inside your data, press `Ctrl+T` (or `Cmd+T` on Mac) to format it as an Excel Table, then choose **Insert > PivotTable** on a new worksheet.

### Exact Field Placement

| Pivot Area | Field Name | Setting / Aggregation |
| :--- | :--- | :--- |
| Rows | `Category` | Default grouping |
| Columns | `Order_Date` | Right-click any date in the pivot > **Group** > select **Months** (and **Years** if spanning multiple years) |
| Values | `Revenue` | Summarize by **Sum**; format as Currency (`$#,##0`) |
| Values | `Order_ID` | Summarize by **Count** (shows number of orders); rename header to `Order Count` |
| Filters | `Status` | Click filter dropdown > uncheck **Refunded** |

### Sorting & Formatting
1. Click any cell in the **Grand Total** column for Revenue, then choose **Data > Sort Largest to Smallest** so top categories appear at the top.
2. Go to **Design > Report Layout > Show in Tabular Form** for cleaner column labels.
3. Right-click inside the pivot > **PivotTable Options** > set *For empty cells show:* `0`.

### Sanity Check
Filter your raw table to exclude `Refunded` and check the sum of `Revenue` in the Excel status bar—it should match your Pivot Table's Grand Total to the cent.
