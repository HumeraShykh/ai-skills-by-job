---
name: formula-builder-and-explainer
description: "Writes clean Excel or Google Sheets formulas from plain-English goals and explains each part step by step. Use when you know the result you want in a spreadsheet but are unsure which formula to write."
---

# Formula Builder and Explainer

## When to use
- You need a lookup, conditional sum, or text formula without trial-and-error guessing.
- You want to understand how a formula works before pasting it into a shared workbook.
- You are switching a workflow between Excel and Google Sheets and need compatible syntax.

## Inputs to ask for
1. Spreadsheet app: Microsoft Excel (version if known) or Google Sheets.
2. Sheet name(s) and exact column letters or sample headers.
3. What result you want in plain English.
4. A 2-to-3-row sample of your data and the expected answer for one row.

## Steps
1. Confirm the target app (Excel vs. Google Sheets) and exact cell references from the user's input.
2. Choose the simplest modern function that solves the goal (such as XLOOKUP, SUMIFS, or TEXTSPLIT) plus a classic fallback if older Excel is used.
3. Write the exact copy-paste formula using clean cell ranges and locked references ($) where needed for dragging down.
4. Break the formula into plain-English parts so the user knows what each argument does.
5. Walk through one sample row showing the expected output.
6. Note one common edge case (such as blank cells or trailing spaces) and how the formula handles it.

## Output format
Return a Markdown guide with:
- `### Copy-Paste Formula` (code block with exact formula)
- `### How It Works` (numbered breakdown of each part)
- `### Compatibility Note` (Excel vs. Google Sheets note and fallback if needed)
- `### Quick Test` (sample row check)
Target length: 180 to 320 words.

## Quality checklist
- [ ] Exact column letters and sheet names match the user's input.
- [ ] Dollar signs ($) lock lookup ranges properly for copying down rows.
- [ ] Formula syntax is valid for the requested spreadsheet app.
- [ ] Blank-cell or not-found handling is included.

## Avoid
- Nesting six IF statements when IFS, XLOOKUP, or SUMIFS is cleaner.
- Inventing column letters that differ from the user's description.
- Using volatile functions like INDIRECT or OFFSET unless strictly required.
