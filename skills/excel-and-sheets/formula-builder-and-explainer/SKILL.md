---
name: formula-builder-and-explainer
description: "Writes Excel or Google Sheets formulas from a plain-English goal, choosing suitable functions, handling blanks and errors safely, and explaining each part. Use when you know the result you want in a spreadsheet but not the formula, or want to understand one before reusing it."
license: MIT
metadata:
  version: "1.0.0"
---

# Formula Builder and Explainer

## When to use
- You can describe the result you need but not the formula that produces it.
- An existing formula works but could be cleaner or more reliable.
- You need to understand a formula before reusing it.

## Inputs to ask for
1. Spreadsheet app and version if known.
2. The result you want, in plain English.
3. Sheet names, column headers and a few sample rows with data types.
4. Where the formula will go and whether it will be copied down.

## Steps
1. Restate the goal as inputs, condition and output, and confirm one sample result.
2. Choose the simplest fit: SUMIFS or COUNTIFS for conditional totals, XLOOKUP or INDEX/MATCH for lookups, FILTER for lists.
3. If XLOOKUP or FILTER may be missing in an older Excel version, offer INDEX/MATCH alternatives.
4. Lock ranges with $ when copying down, or use structured references in tables.
5. Handle blanks, numbers stored as text, missing lookups and division by zero.
6. Use IFERROR only for expected misses, returning a label such as Not found.
7. Explain each part of the formula in order, plainly.
8. Give one sample result to check the formula.

## Output format
Return a Markdown answer with:
- `### Goal Restated` (1 sentence)
- `### Formula` (code block, with the cell where it goes)
- `### How It Works` (numbered explanation of each part)
- `### Edge Cases` (bullets on blanks, misses and errors)
- `### Sample Check` (one sample row and expected result)
Target length: 200 to 400 words.

## Quality checklist
- [ ] The formula uses the user's actual sheet and column references.
- [ ] Functions are supported by the stated app or an alternative is given.
- [ ] Ranges are locked correctly for copying down.
- [ ] Edge cases are handled without hiding real errors.
- [ ] Each part of the formula is explained plainly.

## Avoid
- Writing a complex array formula when SUMIFS or COUNTIFS is enough.
- Using IFERROR to return 0 when the error signals a real problem.
- Assuming functions exist in every Excel version.
- Explaining with jargon instead of the user's own column names.
- Missing details (formula builder and explainer): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
