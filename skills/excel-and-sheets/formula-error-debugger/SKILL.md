---
name: formula-error-debugger
description: "Diagnoses spreadsheet errors like #N/A, #REF!, #VALUE!, #NAME?, and #DIV/0! and provides the corrected formula with a plain-English explanation. Use when a working sheet breaks or a new formula returns an unexpected error."
---

# Formula Error Debugger

## When to use
- A formula shows `#N/A`, `#VALUE!`, `#REF!`, or `#DIV/0!` and you cannot spot why.
- Copying a formula down a column worked on row 2 but broke on row 3.
- A lookup returns an error even though the value looks identical to your eye.

## Inputs to ask for
1. Spreadsheet app (Excel or Google Sheets).
2. The exact formula that is failing.
3. The exact error message or wrong output you see.
4. Sample values in the referenced cells (including data types like text vs. number).

## Steps
1. Identify the error code and list the top 1 to 2 most likely root causes based on the formula.
2. Check for subtle traps: unlocked ranges, numbers stored as text, trailing spaces, mismatched range lengths, or wrong column index.
3. Provide the corrected formula ready to paste back into the sheet.
4. Wrap with IFERROR or IFNA only when a missing value is legitimately expected (not to hide real bugs).
5. Give a 1-minute diagnostic check the user can run on their data to confirm the cause.
6. State one tip to keep the error from returning.

## Output format
Return a Markdown fix with:
- `### Why It Broke` (2 to 3 sentences in plain English)
- `### Fixed Formula` (code block)
- `### Quick Diagnostic Check` (2 short checks)
- `### Prevention Tip` (1 sentence)
Target length: 160 to 300 words.

## Quality checklist
- [ ] Root cause matches the exact error code reported.
- [ ] Fixed formula preserves the user's actual cell references.
- [ ] IFERROR is not used blindly to mask structural mistakes.
- [ ] Diagnostic check helps catch hidden spaces or text-vs-number mismatches.

## Avoid
- Wrapping a broken formula in IFERROR(..., 0) without fixing the underlying bug.
- Guessing unrelated causes before checking the actual formula syntax.
- Using dense technical jargon without plain examples.
