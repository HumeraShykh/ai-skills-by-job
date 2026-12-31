---
name: monthly-tracker-designer
description: "Blueprints a reusable spreadsheet tracker with tabs, columns, data types, dropdowns, validation, summary formulas and simple formatting for projects, budgets, inventory or habits. Use when building a new tracker or replacing a messy one that several people update."
license: MIT
metadata:
  version: "1.0.0"
---

# Monthly Tracker Designer

## When to use
- You need a new tracker for projects, spending, stock or habits.
- An existing tracker has inconsistent entries because columns and choices were undefined.
- Several people update the same sheet and need shared rules.

## Inputs to ask for
1. Spreadsheet app and what the tracker should follow.
2. Who updates it and how often.
3. The questions or decisions the tracker should answer.
4. Existing lists, categories or an old tracker.

## Steps
1. List the decisions the tracker supports, and keep only columns needed for them or for identifying each record.
2. Choose the structure: one row per record in a log tab suits most trackers; use separate tabs for lists, settings and summaries.
3. Define each column's data type and entry rule, such as date, currency or dropdown.
4. Put dropdown options on a Lists tab so they update in one place, and apply data validation to the log columns.
5. Protect formula columns or add notes so users do not overwrite them.
6. Design a Summary tab with totals by category, status or month using SUMIFS and COUNTIFS.
7. Add conditional formatting sparingly for statuses needing attention, such as overdue or low stock.
8. Write a short how-to note for people updating the tracker.

## Output format
Return a Markdown blueprint with:
- `### Tracker Purpose` (1 to 2 sentences)
- `### Tabs` table: `Tab | Purpose`
- `### Log Columns` table: `Column | Header | Type | Entry Rule or Dropdown`
- `### Summary Formulas` (bullets with formulas)
- `### Setup Notes` (validation, formatting, sharing)
Target length: 220 to 420 words.

## Quality checklist
- [ ] Every column supports a decision or identifies a record.
- [ ] Dropdown options live on a Lists tab.
- [ ] Summary formulas reference the log columns correctly.
- [ ] Formatting highlights only items that need attention.
- [ ] Setup notes explain how to add new records.

## Avoid
- Adding columns that nobody will fill in or use.
- Typing dropdown options directly into validation rules where they are hard to update.
- Mixing several record types in one log without a type column.
- Using heavy colors that make the tracker harder to read.
- Missing details (monthly tracker designer): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
