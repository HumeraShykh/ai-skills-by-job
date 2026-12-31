---
name: kpi-summary-tab-builder
description: "Designs a single, uncluttered executive summary tab that pulls key totals and monthly trends from raw spreadsheet tabs. Use when a manager, client, or founder wants one clean overview page without digging through raw rows."
---

# KPI Summary Tab Builder

## When to use
- You send a weekly or monthly spreadsheet update and readers get lost in raw data tabs.
- You want one printable overview tab showing 4 to 6 core numbers plus a monthly trend table.
- You need formulas that update automatically when you paste new rows into your data tab.

## Inputs to ask for
1. Spreadsheet app (Excel or Google Sheets).
2. Your raw data tab name(s) and key column headers.
3. The 4 to 6 metrics that matter most to the reader.
4. Reporting period (weekly, monthly, or year-to-date).

## Steps
1. Organize the summary tab into three clean visual zones: Title & Period Selector, Top KPI Cards (4 to 6 cells), and a Monthly Trend Table.
2. Place a single editable date or month cell at the top so every KPI updates from one control cell.
3. Write exact, copy-paste formulas for each KPI card and month-over-month change.
4. Ensure percentage-change formulas safely handle zero denominators using IF.
5. Recommend 1 or 2 simple charts (line or column) that actually fit the data.
6. Add a short 'Notes & Exceptions' box at the bottom for plain-English context.

## Output format
Return a Markdown layout with:
- `### Layout Map` (3 zones with exact cell positions)
- `### KPI Formulas` table with columns: `Cell | Metric | Formula | Number Format`
- `### Recommended Chart` (1 specific chart type and data range)
Target length: 200 to 360 words.

## Quality checklist
- [ ] All formulas reference a single period selector cell where appropriate.
- [ ] Division-by-zero protection is built into percentage formulas.
- [ ] Summary tab stays under 6 top-line KPIs to avoid clutter.
- [ ] Exact tab and column names match the user's sheet.

## Avoid
- Cramming 20 metrics and pie charts onto one cramped tab.
- Hardcoding dates inside every formula instead of linking to one period cell.
- Mixing raw data entry cells onto the summary tab.
