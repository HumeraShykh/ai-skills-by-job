---
name: kpi-summary-tab-builder
description: "Designs a one-page summary tab that pulls key totals, comparisons and trends from raw spreadsheet tabs, with clear metric definitions, formulas and layout. Use when a manager, client or founder wants one overview page instead of digging through raw rows."
license: MIT
metadata:
  version: "1.0.0"
---

# KPI Summary Tab Builder

## When to use
- A manager or client asks for a one-page overview of results.
- Raw data tabs are detailed but nobody can see the headline numbers quickly.
- A monthly report is rebuilt by hand and should update from formulas instead.

## Inputs to ask for
1. Spreadsheet app and the raw tabs, with column headers and sample rows.
2. The audience and the decisions they make from the summary.
3. The metrics that matter, and how each is defined.
4. The time period and any comparison, such as last month or target.

## Steps
1. Choose five to eight metrics that support the audience decisions; drop numbers nobody acts on.
2. Define each metric: what is counted, which rows are included, and the time period.
3. Pick a comparison for each metric, such as previous period or target.
4. Write SUMIFS, COUNTIFS or AVERAGEIFS formulas with date ranges built from a period selector cell.
5. Add a period selector so the summary switches months without editing formulas.
6. Lay out the tab: selector and title on top, metrics next, then a small monthly trend table.
7. Add data checks, such as rows with missing dates, so raw data problems are visible.
8. Note any metric the available data cannot support.

## Output format
Return a Markdown design with:
- `### Summary Purpose` (1 to 2 sentences)
- `### Metrics` table: `Metric | Definition | Formula | Comparison`
- `### Layout` (top-to-bottom description of the tab)
- `### Data Checks` (bullets)
- `### Gaps` (metrics that need more data, or "None")
Target length: 220 to 420 words.

## Quality checklist
- [ ] Each metric has a precise definition and time period.
- [ ] Formulas reference the user's actual tabs and columns.
- [ ] Comparisons are shown in clear units.
- [ ] The period can be changed from one selector cell.
- [ ] Metrics that lack data are listed as gaps.

## Avoid
- Filling the summary with every available number.
- Hard-coding dates inside formulas so the summary must be edited monthly.
- Mixing metrics with different time periods without labelling them.
- Presenting targets or benchmarks the user did not provide.
- Missing details (kpi summary tab builder): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
