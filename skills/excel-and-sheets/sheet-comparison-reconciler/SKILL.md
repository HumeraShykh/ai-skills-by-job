---
name: sheet-comparison-reconciler
description: "Shows how to compare two spreadsheet lists or exports to find missing rows, new entries, duplicates and mismatched values, using matching keys, helper columns and lookups. Use when reconciling invoices against bank exports, comparing inventory counts, or merging two contact lists."
license: MIT
metadata:
  version: "1.0.0"
---

# Sheet Comparison Reconciler

## When to use
- Two lists that should match, such as invoices and payments, need reconciling.
- A stock count or updated export must be compared with an earlier version.
- Two contact or customer lists need merging without duplicates.

## Inputs to ask for
1. Spreadsheet app and the two lists, with headers and sample rows.
2. The column or columns that identify the same record in both lists.
3. Which values should match, such as amounts, quantities or emails.
4. What should happen with differences once found.

## Steps
1. Choose the matching key. Prefer a unique ID; otherwise build a cleaned key from fields such as email or name plus date.
2. Clean keys before matching: trim spaces, align casing, and check for leading zeros lost from IDs.
3. Check each list for duplicate keys, because duplicates cause double matches.
4. Find rows in list A missing from list B, and rows in list B missing from list A, using COUNTIF or XLOOKUP helper columns.
5. For matched rows, compare the values that should agree, allowing a small tolerance for rounding.
6. Label each row with a status: Matched, Missing in B, Missing in A, or Value mismatch.
7. Summarize counts by status so the size of the difference is clear.
8. List follow-up actions for each status without changing the source lists.

## Output format
Return a Markdown reconciliation plan with:
- `### Matching Key` (chosen key and cleaning needed)
- `### Helper Columns` table: `Column | Purpose | Formula`
- `### Status Rules` (how each status is assigned)
- `### Summary Counts` (formulas for each status)
- `### Follow-Up Actions` (bullets by status)
Target length: 200 to 400 words.

## Quality checklist
- [ ] The matching key is unique or duplicates are flagged.
- [ ] Keys are cleaned before comparison.
- [ ] Missing rows are checked in both directions.
- [ ] Each row receives one clear status.
- [ ] Source lists are not changed by the plan.

## Avoid
- Matching on names alone when spelling or order varies.
- Ignoring duplicate keys that cause false matches.
- Treating small rounding differences as mismatches without tolerance.
- Deleting unmatched rows before they are reviewed.
- Missing details (sheet comparison reconciler): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
