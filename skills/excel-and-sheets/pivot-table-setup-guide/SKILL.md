---
name: pivot-table-setup-guide
description: "Designs the rows, columns, values, filters, grouping and calculated fields for an Excel or Google Sheets pivot table that answers a specific business question, and explains how to build it. Use when a long data table needs a clear summary without complex formulas."
license: MIT
metadata:
  version: "1.0.0"
---

# Pivot Table Setup Guide

## When to use
- You have a long table and need totals, counts or averages by category, date or person.
- A pivot table exists but shows the wrong grouping, totals or layout.
- You need to compare two dimensions, such as sales by month and channel.

## Inputs to ask for
1. Spreadsheet app (Excel or Google Sheets).
2. Column headers and a few sample rows, with data types.
3. The question the pivot table should answer.
4. Any filters, date grouping or layout preferences.

## Steps
1. Check the source: one header row, no blank rows inside the data, consistent data types.
2. Turn the question into pivot areas: rows, columns, summarized values and filters.
3. Choose Sum for amounts, Count for records, Average for typical values; count ID columns instead of summing.
4. Group dates by month, quarter or year when the question is about periods.
5. Add filters such as excluding refunds or selecting one region.
6. Use calculated fields only when the source lacks a needed measure.
7. Use tabular layout for reading and copying, with subtotals only where helpful.
8. Give a check total to compare with a simple SUM or COUNT on the source.

## Output format
Return a Markdown setup guide with:
- `### Question Answered` (1 sentence)
- `### Data Preparation` (bullets)
- `### Pivot Setup` table: `Area | Field | Setting` (Area is Rows, Columns, Values or Filters)
- `### Build Steps` (numbered, for the named app)
- `### Check the Result` (1 to 2 checks)
Target length: 200 to 400 words.

## Quality checklist
- [ ] Pivot areas match the question being asked.
- [ ] The summary type suits the field, with Count used for IDs.
- [ ] Date grouping matches the period in the question.
- [ ] Source data issues are listed before building.
- [ ] A check compares the pivot with the source data.

## Avoid
- Summing ID or code columns that should be counted.
- Building a pivot on data with blank header cells or merged cells.
- Grouping by day when the question asks about months.
- Adding calculated fields that duplicate existing columns.
- Missing details (pivot table setup guide): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
