---
name: sheet-comparison-reconciler
description: "Shows how to compare two spreadsheet lists or exports to find missing rows, new entries, and mismatched amounts. Use when reconciling invoices against bank exports, comparing inventory counts, or merging two contact lists."
---

# Sheet Comparison Reconciler

## When to use
- You need to match an order export against a payout report and spot missing items.
- You have last month's customer list and this month's list and want to see who joined or left.
- Two team members edited separate copies of a list and you need to compare them.

## Inputs to ask for
1. Spreadsheet app (Excel or Google Sheets).
2. Names of the two tabs (for example, `List_A` and `List_B`).
3. The unique matching key column in each tab (such as Email, Order ID, or SKU).
4. Optional value column to compare for mismatches (such as Amount or Quantity).

## Steps
1. Verify the unique identifier column on both tabs and note any cleanup needed (like TRIM or LOWER) before matching.
2. Write a lookup formula on `List_A` to flag rows present in `List_B` versus missing from `List_B`.
3. Write the reverse check on `List_B` to catch items that exist only in `List_B`.
4. If comparing a numeric column (like Amount), add a Difference column (`List_A - List_B`) with a tolerance check.
5. Provide a short 3-row summary box counting Matches, Missing in B, Missing in A, and Amount Mismatches.
6. Explain how to filter the status column to resolve discrepancies cleanly.

## Output format
Return a Markdown reconciliation guide with:
- `### Step 1: Check List_A Against List_B` (exact helper column formulas)
- `### Step 2: Check List_B Against List_A` (exact helper column formula)
- `### Step 3: Reconciliation Summary Box` (small table with COUNTIF formulas)
Target length: 200 to 360 words.

## Quality checklist
- [ ] Comparison runs in both directions so nothing is missed.
- [ ] Exact tab names and column letters from the user are used.
- [ ] Amount mismatch formula handles missing rows without showing #N/A.
- [ ] Summary counts let the user see total discrepancies immediately.

## Avoid
- Checking only List A against List B and forgetting extra rows sitting in List B.
- Comparing floating-point totals without rounding to 2 decimal places.
- Advising manual eye-scanning for lists over 20 rows.
