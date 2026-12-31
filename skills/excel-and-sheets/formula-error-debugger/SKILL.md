---
name: formula-error-debugger
description: "Diagnoses spreadsheet errors such as #N/A, #REF!, #VALUE!, #NAME?, #DIV/0!, #SPILL! and wrong results without an error code, finds the likely cause, and gives a corrected formula with a check to confirm it. Use when a working sheet breaks, a copied formula fails on some rows, or a result looks wrong."
license: MIT
metadata:
  version: "1.0.0"
---

# Formula Error Debugger

## When to use
- A formula shows an error code and you cannot see why.
- A formula works on one row but fails after being copied down.
- A lookup or calculation returns a blank or wrong value though the data looks correct.

## Inputs to ask for
1. Spreadsheet app (Excel or Google Sheets).
2. The exact formula and the cell it is in.
3. The error code or wrong result shown.
4. Sample values in the referenced cells, including whether they are text or numbers.

## Steps
1. Match the error code to its usual causes: #N/A for no match, #REF! for deleted references, #VALUE! for wrong data types, #NAME? for misspelled functions or missing quotes, #DIV/0! for division by zero, #SPILL! for blocked spill ranges.
2. If there is no error but the result is wrong, suspect ranges that shifted when copied, numbers stored as text, trailing spaces or mixed date formats.
3. Check whether the formula changed between rows; a lookup range without $ signs moves down when copied.
4. Give the corrected formula with the user's own references.
5. Wrap with IFNA or IFERROR only when a missing value is expected, and return a clear label instead of 0.
6. Provide one or two diagnostic checks the user can run to confirm the cause.
7. Suggest one prevention step, such as converting data to a table or validating inputs.

## Output format
Return a Markdown fix with:
- `### Likely Cause` (2 to 3 sentences)
- `### Fixed Formula` (code block, with where to paste it)
- `### Confirm the Cause` (1 to 2 checks)
- `### Prevention` (1 sentence)
Target length: 180 to 360 words.

## Quality checklist
- [ ] The cause matches the error code or wrong result reported.
- [ ] The fixed formula keeps the user's cell references.
- [ ] IFERROR is not used to hide structural mistakes.
- [ ] The diagnostic check can confirm the suspected cause.

## Avoid
- Wrapping a broken formula in IFERROR(..., 0) without fixing the cause.
- Guessing causes before reading the actual formula.
- Changing data types across a sheet without warning about side effects.
- Missing details (formula error debugger): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
