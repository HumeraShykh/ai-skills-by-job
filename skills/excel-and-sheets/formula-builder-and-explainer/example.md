# Example: Formula Builder and Explainer

## Example input
App: Excel (Microsoft 365). Sheet "Sales": A Date, B Region, C Product, D Units, E Revenue. Data in rows 2 to 500.
Sheet "Summary": B2 contains a region name, C2 should show total revenue for that region in March 2026.
Need the formula for C2 and an explanation.

## Example output
### Goal Restated
Add up Revenue in column E for rows where Region matches Summary!B2 and Date falls in March 2026.

### Formula
Enter in Summary!C2:
```
=SUMIFS(Sales!$E$2:$E$500, Sales!$B$2:$B$500, $B2, Sales!$A$2:$A$500, ">="&DATE(2026,3,1), Sales!$A$2:$A$500, "<="&DATE(2026,3,31))
```

### How It Works
1. `Sales!$E$2:$E$500` is the revenue range being added.
2. `Sales!$B$2:$B$500, $B2` keeps only rows whose region matches the name in B2.
3. `">="&DATE(2026,3,1)` keeps rows dated on or after 1 March 2026.
4. `"<="&DATE(2026,3,31)` keeps rows dated on or before 31 March 2026.
5. The $ signs lock the Sales ranges so the formula can be copied down for other regions.

### Edge Cases
- If the region name in B2 is misspelled, the result is 0; compare spelling with the Sales sheet.
- If dates are stored as text, the date conditions will not match; check with `=ISNUMBER(Sales!A2)`.
- If sales may extend past row 500, convert the data to a table or extend the ranges.

### Sample Check
If B2 is "North" and the North rows dated in March 2026 have revenues 120, 80 and 50, C2 should show 250.
