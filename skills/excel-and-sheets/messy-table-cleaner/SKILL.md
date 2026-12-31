---
name: messy-table-cleaner
description: "Gives step-by-step cleanup rules, helper formulas and checks for fixing inconsistent dates, extra spaces, mixed casing, split columns, mixed units and duplicate rows in a spreadsheet. Use when preparing a raw CSV export, form responses or a shared list for reporting, lookups or mail merge."
license: MIT
metadata:
  version: "1.0.0"
---

# Messy Table Cleaner

## When to use
- A CSV export or form response sheet has inconsistent dates, spacing, casing or duplicates.
- Lookups or pivot tables fail because the same value is written in several ways.
- A list must be cleaned before a mail merge, import or handover.

## Inputs to ask for
1. Spreadsheet app (Excel or Google Sheets).
2. Column headers and 5 to 15 sample rows showing the problems.
3. What the cleaned data will be used for.
4. Rules that matter, such as date format, country or required columns.

## Steps
1. Duplicate the raw data to a backup tab before changing anything.
2. Profile each column: distinct formats, odd values and blanks.
3. Fix invisible problems first: TRIM for extra spaces, SUBSTITUTE or CLEAN for non-breaking spaces.
4. Standardize casing with PROPER, UPPER or LOWER only where casing has no meaning.
5. Convert text dates carefully, confirming whether the source is day-first or month-first.
6. Split combined columns with SPLIT, TEXTSPLIT or Text to Columns, then check odd rows.
7. Find duplicates with COUNTIF, and decide whether they are true repeats before removing them.
8. Keep cleanup formulas in helper columns, then paste values once checked.
9. Finish with counts of rows, blanks and remaining odd values.

## Output format
Return a Markdown cleanup plan with:
- `### Problems Found` table: `Column | Problem | Example`
- `### Cleanup Steps` (numbered, each with a formula or menu action)
- `### Duplicate Decision` (how duplicates are identified and handled)
- `### Final Checks` (bullets)
Target length: 220 to 420 words.

## Quality checklist
- [ ] A backup of the raw data is part of the plan.
- [ ] Cleaning rules match the problems visible in the sample rows.
- [ ] Date order is confirmed rather than assumed.
- [ ] Duplicates are reviewed before removal.
- [ ] Final checks confirm row counts and remaining issues.

## Avoid
- Editing the only copy of the raw data.
- Applying PROPER to codes, emails or product IDs where casing matters.
- Deleting duplicates that are actually separate records.
- Assuming day-first or month-first dates without checking.
- Missing details (messy table cleaner): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
