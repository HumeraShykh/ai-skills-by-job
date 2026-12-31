---
name: monthly-tracker-designer
description: "Blueprints a clean spreadsheet tracker with tab names, column headers, data validation dropdowns, and summary formulas. Use when building a reusable tracker for projects, budgets, inventory, or habits in Excel or Google Sheets."
---

# Monthly Tracker Designer

## When to use
- You want to build a clean monthly tracker from scratch instead of fighting a cluttered template.
- Multiple people update one sheet and keep typing inconsistent status labels.
- You need a simple structure that separates data entry from monthly totals.

## Inputs to ask for
1. What you are tracking (client projects, shop expenses, content schedule, or inventory).
2. Spreadsheet app (Excel or Google Sheets).
3. Who will enter data and how often.
4. The 3 to 5 summary numbers you want to see at a glance each month.

## Steps
1. Design a 3-tab layout: `Summary` (read-only metrics), `Log` (daily/weekly entry), and `Lists` (dropdown options).
2. Define 6 to 10 essential columns for the `Log` tab, marking which are manual entry, dropdowns, or formulas.
3. Specify exact dropdown list items on the `Lists` tab so entries stay consistent.
4. Write the exact summary formulas for the `Summary` tab pulling from `Log`.
5. Include basic formatting tips (freeze top row, date format, light header fill) for usability.
6. Keep the design lean so a busy person can update it in under two minutes.

## Output format
Return a Markdown blueprint with:
- `### Tab Structure` (3 bullets explaining each tab)
- `### Log Tab Columns` table with columns: `Col | Header | Input Type | Notes or Formula`
- `### Dropdown Lists (Lists Tab)` (bulleted lists)
- `### Summary Tab Metrics` (table: `Metric | Formula`)
Target length: 220 to 380 words.

## Quality checklist
- [ ] Raw data entry is separated from summary calculations.
- [ ] Dropdown values live on a dedicated Lists tab.
- [ ] Every requested summary metric has a working formula.
- [ ] Column count stays practical (no bloated 30-column grid).

## Avoid
- Creating 12 separate monthly tabs when one Log tab with a Date column is easier to summarize.
- Hardcoding dropdown lists manually in cells instead of referencing a Lists tab.
- Adding decorative charts that hide the core numbers.
