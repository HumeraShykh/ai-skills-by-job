---
name: pivot-table-setup-guide
description: "Designs the exact Rows, Columns, Values, and Filters for an Excel or Google Sheets pivot table to answer specific business questions. Use when you have a long data table and want a clean summary without writing complex formulas."
---

# Pivot Table Setup Guide

## When to use
- You have hundreds of sales, expense, or support rows and need a quick monthly summary.
- You open the Pivot Table editor and do not know which field goes into Rows versus Values.
- You want to group dates by month or quarter and sort top performers cleanly.

## Inputs to ask for
1. Spreadsheet app (Excel or Google Sheets).
2. Exact list of column headers in your data table.
3. The 1 to 3 business questions you want the summary to answer.
4. Any records that should be excluded (such as canceled orders or test rows).

## Steps
1. Check that the source data is flat (one header row, no merged cells, no subtotal rows inside the table).
2. Map each business question to the exact Pivot Table areas: Rows, Columns, Values, and Filters.
3. Specify the aggregation method (SUM, COUNT, AVERAGE) and number format for each Value field.
4. Explain how to group date fields by Month or Quarter if time trends are requested.
5. Add sorting instructions so the highest or most recent items appear first.
6. Include one quick sanity check to verify the pivot grand total matches the raw data.

## Output format
Return a Markdown setup guide with:
- `### Before You Insert the Pivot Table` (2 short prep checks)
- `### Exact Field Placement` table with columns: `Pivot Area | Field Name | Setting / Aggregation`
- `### Sorting & Formatting` (3 numbered steps)
- `### Sanity Check` (1 verification step)
Target length: 180 to 320 words.

## Quality checklist
- [ ] Every column name matches the user's stated headers.
- [ ] Aggregation (SUM vs. COUNT) is explicitly named.
- [ ] Exclusions are placed cleanly in the Filters area.
- [ ] Steps match the user's chosen spreadsheet app.

## Avoid
- Putting high-cardinality text fields (like customer notes) into Columns.
- Leaving out date grouping instructions when the user asks for monthly totals.
- Assuming the user knows where pivot menus live without clear labels.
