---
name: conditional-format-planner
description: "Plans color-coding rules for Excel or Google Sheets, choosing built-in conditions or custom formulas, setting rule order, and picking readable colors. Use when overdue tasks, low stock, duplicates or outliers should stand out, or existing highlighting has become confusing."
license: MIT
metadata:
  version: "1.0.0"
---

# Conditional Format Planner

## When to use
- Rows such as overdue tasks or low stock should stand out without manual coloring.
- Existing conditional formatting overlaps, conflicts or looks cluttered.
- A rule needs a formula, for example highlighting a whole row based on one column.

## Inputs to ask for
1. Spreadsheet app (Excel or Google Sheets) and the sheet or range to format.
2. Column headers and a few sample rows, including data types.
3. What should stand out and what it means to the reader.
4. Existing rules or colors that must stay.

## Steps
1. Turn each goal into a precise condition with its threshold, such as due before today and status not Done.
2. Use built-in conditions for simple comparisons, blanks or duplicates; use custom formulas when a rule depends on another column.
3. Write formulas for the first row of the range, locking columns with $ to format whole rows.
4. Decide how blanks are treated; add a not-blank test so empty cells are not flagged.
5. Order rules so the most important wins, using stop-if-true where available.
6. Limit highlights to two or three colors, and add text or icons when meaning must be clear without color.
7. Check that text stays readable on each highlight color.
8. Give test rows that should and should not be highlighted.

## Output format
Return a Markdown plan with:
- `### Formatting Goal` (1 to 2 sentences)
- `### Rules` table: `Order | Applies To | Condition | Rule Type or Formula | Format`
- `### Setup Steps` (numbered, for the named app)
- `### Test Rows` (rows that should and should not highlight)
Target length: 200 to 380 words.

## Quality checklist
- [ ] Each rule states its exact condition and range.
- [ ] Custom formulas use correct $ locking for rows or columns.
- [ ] Blank cells are handled deliberately.
- [ ] Rule order resolves overlaps.
- [ ] Colors stay limited and text remains readable.

## Avoid
- Using many colors that make the sheet harder to scan.
- Highlighting blank cells by accident with date or number rules.
- Writing formulas for the wrong starting row of the range.
- Relying on color alone for critical warnings.
- Missing details (conditional format planner): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
