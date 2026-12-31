---
name: messy-table-cleaner
description: "Gives step-by-step cleanup rules and helper formulas to fix inconsistent dates, extra spaces, mixed casing, and duplicate rows in a spreadsheet. Use when preparing a raw CSV export for reporting or mailing."
---

# Messy Table Cleaner

## When to use
- You exported a contact or order CSV full of extra spaces, ALL CAPS names, and mixed date formats.
- Duplicate rows are skewing your totals and you need a safe way to spot them first.
- You want repeatable cleanup steps without overwriting your original raw data.

## Inputs to ask for
1. Spreadsheet app (Excel or Google Sheets).
2. Column headers and 3 to 5 example messy rows.
3. Which fields matter most for matching duplicates (such as email or order ID).
4. Desired final format for dates, names, or phone numbers.

## Steps
1. Instruct the user to keep the raw export untouched on a `Raw_Data` tab and clean on a `Clean_Data` tab.
2. Identify every data quality issue visible in the sample rows (whitespace, casing, dates, duplicates, blanks).
3. Provide one exact helper formula per messy column to standardize values safely.
4. Give a duplicate-flagging formula using COUNTIF so the user can inspect duplicates before deleting anything.
5. Add a short final check to convert formulas to static values once verified.
6. Summarize the cleanup sequence in order so dependent fixes happen cleanly.

## Output format
Return a Markdown cleanup plan with:
- `### Issues Spotted` (bulleted list)
- `### Column Cleanup Formulas` table with columns: `Column | Problem | Helper Formula | Result Example`
- `### Safe Duplicate Check` (formula and 2-step review instruction)
Target length: 200 to 360 words.

## Quality checklist
- [ ] Original raw data is preserved on its own tab.
- [ ] Every messy column from the sample has a concrete formula.
- [ ] Duplicates are flagged for review before deletion.
- [ ] Formulas match the requested spreadsheet app.

## Avoid
- Telling the user to run destructive Find & Replace across the whole sheet blindly.
- Deleting duplicates without checking which row has newer information.
- Writing complicated regex formulas when TRIM, CLEAN, and PROPER work.
