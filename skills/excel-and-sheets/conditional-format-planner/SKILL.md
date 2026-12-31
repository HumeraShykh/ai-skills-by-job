---
name: conditional-format-planner
description: "Creates clear color-coding rules and custom formulas for Excel or Google Sheets to highlight overdue tasks, low stock, or outliers. Use when you want important rows to stand out visually without turning a sheet into a rainbow."
---

# Conditional Format Planner

## When to use
- You want overdue tasks or low inventory rows to turn light red automatically.
- You tried highlighting a whole row based on one column and only the first cell changed color.
- Your sheet has too many competing colors and you need a calm, readable color system.

## Inputs to ask for
1. Spreadsheet app (Excel or Google Sheets).
2. Table range (for example, A2:G200) and the key columns driving the rules.
3. The 2 to 4 conditions you want highlighted (such as Overdue, Due Soon, or Complete).

## Steps
1. Limit the design to 3 or 4 high-signal rules so colors stay meaningful.
2. Write exact custom formulas using a locked column (`$E2`) and relative row so the entire row highlights cleanly.
3. Order rules by priority (most urgent condition first) so overlapping rules do not override alerts.
4. Assign calm, readable soft fills with dark text (avoid bright neon fills).
5. Give the exact menu path in Excel or Google Sheets to apply the rules to the target range.
6. Include one blank-row guard (`$A2<>""`) so empty rows at the bottom do not light up.

## Output format
Return a Markdown rule plan with:
- `### Rule Order & Formulas` table with columns: `Priority | Condition | Apply to Range | Custom Formula | Suggested Fill & Text`
- `### How to Apply` (3 to 4 numbered steps for the chosen app)
- `### Readability Tip` (1 sentence)
Target length: 180 to 320 words.

## Quality checklist
- [ ] Column letters are locked with `$` while row numbers stay relative.
- [ ] Blank rows are excluded from triggering alert colors.
- [ ] Rules are ordered from highest priority to lowest.
- [ ] Colors use soft, accessible fills with readable text.

## Avoid
- Assigning 8 different colors that force readers to memorize a legend.
- Using dark red or bright yellow fills that make black text hard to read.
- Forgetting `$` on the column letter when highlighting full rows.
